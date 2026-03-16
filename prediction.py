from sklearn.linear_model import LinearRegression
import numpy as np

def subscriber_prediction(data):

    x = np.arange(len(data)).reshape(-1,1)

    model = LinearRegression()

    model.fit(x,data)

    future = np.array([[len(data)+30]])

    pred = model.predict(future)

    return int(pred[0])