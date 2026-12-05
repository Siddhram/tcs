import re
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import Embedding,LSTM,Dense,Dropout

data=pd.read_csv("amazon_alexa.csv",delimiter="\t")

reviews=data["verified_reviews"]

labels=data["feedback"]

def clean(text):

    text=text.lower()

    text=re.sub("[^a-z ]","",text)

    return text

reviews=reviews.apply(clean)

tokenizer=Tokenizer(num_words=5000)

tokenizer.fit_on_texts(reviews)

X=tokenizer.texts_to_sequences(reviews)

X=pad_sequences(X,maxlen=100)

y=np.array(labels)

X_train,X_test,y_train,y_test=train_test_split(
X,y,test_size=0.2,random_state=42
)

model=Sequential()

model.add(Embedding(5000,128,input_length=100))

model.add(LSTM(128))

model.add(Dropout(0.5))

model.add(Dense(64,activation="relu"))

model.add(Dense(1,activation="sigmoid"))

model.compile(
optimizer="adam",
loss="binary_crossentropy",
metrics=["accuracy"]
)

model.fit(
X_train,
y_train,
epochs=10,
batch_size=32,
validation_split=0.2
)

loss,acc=model.evaluate(X_test,y_test)

print("Accuracy:",acc)

pred=(model.predict(X_test)>0.5)

print(classification_report(y_test,pred))