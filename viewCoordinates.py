import pickle

with open('CarParkPos', 'rb') as f:
    posList = pickle.load(f)

print("Parking Slot Coordinates:\n")

for i, pos in enumerate(posList):
    print(f"Slot {i+1}: {pos}")