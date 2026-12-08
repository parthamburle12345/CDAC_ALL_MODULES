import numpy as np

X_train = np.array([
    [0.2, 0.2],  # Pair 1: No
    [0.5, 0.4],  # Pair 2: No
    [0.8, 0.7],  # Pair 3: Yes
])
y_train = np.array([0, 0, 1])  # 0 = NO, 1 = YES

w = np.array([2.0, 1.0])

# TODO 1: Compute raw_train = X_train @ w and print raw signal for each training pair
raw_train = None

# TODO 2: Compute max_no_raw, min_yes_raw, midpoint tipping_point, and bias b = -tipping_point
b = None

# TODO 3: Define sigmoid(z), compute z_train and a_train, and verify training accuracy (threshold 0.5)

X_new = np.array([
    [0.1, 0.3],  # New 1: Clear sky, light wind -> expect NO (0)
    [0.6, 0.5],  # New 2: Moderate clouds + breeze -> expect NO (0)
    [0.7, 0.6],  # New 3: Fairly cloudy + breezy -> expect YES (1)
    [0.9, 0.8],  # New 4: Heavy clouds + strong wind -> expect YES (1)
])
y_new = np.array([0, 0, 1, 1])

# TODO 4: Compute raw_new, z_new, a_new for X_new, print predictions vs expected, and print new data accuracy
