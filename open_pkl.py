
import pickle

# Load PKL file
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

print("PKL File Loaded Successfully!")
print(model)

# Check model type
print("Model Type:", type(model))
