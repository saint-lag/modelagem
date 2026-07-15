import numpy as np

data = np.load('bumpy_data.npz')

x = data['x']
h = data['h']
road1 = data['road1']
road2 = data['road2']
road3 = data['road3']



if __name__ == '__main__':
    print("x:", x)
    print("h:", h)
    print("road1:", road1)
    print("road2:", road2)
    print("road3:", road3)