import re
import numpy as np
import pandas as pd

from sklearn.preprocessing import LabelEncoder

from sklearn.model_selection import train_test_split

from sklearn.metrics import classification_report

from tensorflow.keras.preprocessing.text import Tokenizer

from tensorflow.keras.preprocessing.sequence import pad_sequences

from tensorflow.keras.utils import to_categorical

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import Embedding,LSTM,Dense,Dropout

data=pd.read_csv("Tweets.csv")

tweets=data["text"]

labels=data["airline_sentiment"]

def clean(text):

    text=text.lower()

    text=re.sub(r"http\S+"," ",text)

    text=re.sub(r"@\w+"," ",text)

    text=re.sub(r"#"," ",text)

    text=re.sub(r"[^a-z ]"," ",text)

    return text

tweets=tweets.apply(clean)

encoder=LabelEncoder()

y=encoder.fit_transform(labels)

y=to_categorical(y)

tokenizer=Tokenizer(num_words=10000)

tokenizer.fit_on_texts(tweets)

X=tokenizer.texts_to_sequences(tweets)

X=pad_sequences(X,maxlen=50)

X_train,X_test,y_train,y_test=train_test_split(
X,y,test_size=0.2,random_state=42
)

model=Sequential()

model.add(Embedding(10000,128,input_length=50))

model.add(LSTM(128))

model.add(Dropout(0.5))

model.add(Dense(64,activation="relu"))

model.add(Dense(3,activation="softmax"))

model.compile(
optimizer="adam",
loss="categorical_crossentropy",
metrics=["accuracy"]
)

model.fit(
X_train,
y_train,
epochs=10,
batch_size=64,
validation_split=0.2
)

loss,acc=model.evaluate(X_test,y_test)

print("Accuracy:",acc)

pred=np.argmax(model.predict(X_test),axis=1)

actual=np.argmax(y_test,axis=1)

print(
classification_report(
actual,
pred,
target_names=encoder.classes_
)
)