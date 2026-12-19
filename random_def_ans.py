import pandas as pd
import random

def random_def_ans(n):
    data = pd.read_excel('words.ods')

    weights = data["Frequency"]/data["Frequency"].sum()
    weights = weights ** 0.5
    data = data.sample(n=n, weights=weights, replace=False)

    return data["Definition"].tolist(), data["Word"].tolist()

if __name__ == "__main__":
    print("Test")
    for i in range(100):
        output = random_def_ans(10)
        if len(output[0])!=10:
            print("ERROR")
            print ("The number of attempt -", i)
            break
    output = random_def_ans(7)
    print(output)