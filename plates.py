import json #allows the program to convert python data into JSON format and write it to a file
import csv #imports CSV module to read and process CSV data  
import requests #allows program to retrieve data from the internet 
from io import StringIO #makes the CSV text act like a file so the CSV module can read it 

class LicensePlate:
    def __init__(self, state, plate_title, source_img):
        self.state = state #stores the state for each license plate
        self.plate_title = plate_title #stores the plate title for each license plate
        self.source_img = source_img #stores the source image URL for each license plate
        
    def to_dict(self): #converts license plate object into a dictonary 
        return #returns dict containing license plates state title and source image 
        {
            "state": self.state,
            "plate_title": self.plate_title,
            "source_img": self.source_img
        }

class TreeNode: #creates nodes for our tree 
    def __init__(self, name): 
        self.name = name 
        self.children = [] #an empty list for each node to store its children
        self.plates = [] #an empty list for each node to store its license plates

    def add_child(self, node):
        self.children.append(node) #adds a child node to the current nodes children list 

    def add_plate(self, plate):
        self.plates.append(plate)  #adds a license plate to the current nodes plate list 

    def to_dict(self):
        return # returns a dictionary containing the nodes name its plates and its children.

        {
            "name": self.name,
            "plates": [p.to_dict() for p in self.plates],
            "children": [child.to_dict() for child in self.children]
        }
    
class Tree:
    def __init__(self):
        self.root = TreeNode("License Plates") #creates root/top of the tree 

    def add_path(self, path): #builds tree using a path 
        current = self.root # start at top 

        for part in path: # move through each level of tree
            found = None 
            for child in current.children: #checks if node already exists 
                if child.name == part:
                    found = child
                    break

            if not found: #if node isnt found create it and add it as a child 
                found = TreeNode(part)
                current.add_child(found)

            current = found

        return current
        
    def to_json(self, filename="plates.json"):#takes the tree and saves it as a JSON file 
        with open(filename, "w") as f: #opens a file for writing
            json.dump(self.root.to_dict(), f, indent=4) 
      

# Good license plate database
url = "https://raw.githubusercontent.com/jonkeegan/us-license-plates/refs/heads/main/us-license-plates.csv"

def scrape_license_plates(): #loads the data and builds the tree 
    tree = Tree() #tree obj that will store everything 

    response = requests.get(url) #downloads CSV file from the URL 
    data = StringIO(response.text) #takes CSV text and makes it readable like a file 
    reader = csv.DictReader(data) #reads each row as a dictionary using column names 

    for row in reader: # goes through every row in CSV 
    # extracts the state plate title and image from the row 
        state = row.get("state") 
        title = row.get("plate_title")
        img = row.get("source_img")

        plate = LicensePlate(state, title, img) #creates license plate obj with that data 

        node = tree.add_path(["United States", state]) # create or finds a node for that state 
        node.add_plate(plate) # stores the plate in that state's node 

    tree.to_json() #writes the tree to a JSON file 

    return tree
