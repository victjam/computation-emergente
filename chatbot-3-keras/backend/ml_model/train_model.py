import json
import pickle
import random
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.preprocessing import LabelEncoder

print("Descargando recursos de NLTK...")
nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

class ChatbotTrainer:
    def __init__(self, intents_file='../data/intents.json'):
        self.lemmatizer = WordNetLemmatizer()
        self.intents_file = intents_file
        self.words = []
        self.classes = []
        self.documents = []
        self.ignore_chars = ['?', '!', '.', ',']

    def load_intents(self):
        print(f"\n📖 Cargando intenciones desde {self.intents_file}...")
        with open(self.intents_file, 'r', encoding='utf-8') as file:
            self.intents = json.load(file)
        print(f"✓ Cargadas {len(self.intents['intents'])} intenciones")

    def preprocess_data(self):
        print("\n🔄 Preprocesando datos...")

        for intent in self.intents['intents']:
            for pattern in intent['patterns']:
                word_list = nltk.word_tokenize(pattern.lower())
                self.words.extend(word_list)

                self.documents.append((word_list, intent['tag']))

                if intent['tag'] not in self.classes:
                    self.classes.append(intent['tag'])

        self.words = [
            self.lemmatizer.lemmatize(word.lower())
            for word in self.words
            if word not in self.ignore_chars
        ]
        self.words = sorted(set(self.words))
        self.classes = sorted(set(self.classes))

        print(f"✓ {len(self.words)} palabras únicas en el vocabulario")
        print(f"✓ {len(self.classes)} clases (intenciones) identificadas")
        print(f"✓ {len(self.documents)} patrones de entrenamiento")

    def create_training_data(self):
        print("\n🎯 Creando datos de entrenamiento...")

        training = []
        output_empty = [0] * len(self.classes)

        for document in self.documents:
            bag = []
            word_patterns = document[0]

            word_patterns = [
                self.lemmatizer.lemmatize(word.lower())
                for word in word_patterns
            ]

            for word in self.words:
                bag.append(1 if word in word_patterns else 0)

            output_row = list(output_empty)
            output_row[self.classes.index(document[1])] = 1

            training.append([bag, output_row])

        random.shuffle(training)
        training = np.array(training, dtype=object)

        self.train_x = np.array([item[0] for item in training])
        self.train_y = np.array([item[1] for item in training])

        print(f"✓ Forma de entrada: {self.train_x.shape}")
        print(f"✓ Forma de salida: {self.train_y.shape}")

    def build_model(self):
        print("\n🏗️  Construyendo modelo de red neuronal...")

        self.model = keras.Sequential([
            layers.Input(shape=(len(self.train_x[0]),)),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(len(self.train_y[0]), activation='softmax')
        ])

        self.model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )

        print("✓ Modelo construido exitosamente")
        self.model.summary()

    def train_model(self, epochs=200, batch_size=8):
        print(f"\n🚀 Entrenando modelo por {epochs} épocas...")

        history = self.model.fit(
            self.train_x,
            self.train_y,
            epochs=epochs,
            batch_size=batch_size,
            verbose=1
        )

        print(f"\n✓ Entrenamiento completado!")
        print(f"  Precisión final: {history.history['accuracy'][-1]:.4f}")
        print(f"  Pérdida final: {history.history['loss'][-1]:.4f}")

    def save_model(self):
        print("\n💾 Guardando modelo y metadatos...")

        self.model.save('chatbot_model.keras')
        print("✓ Modelo guardado en: chatbot_model.keras")

        with open('words.pkl', 'wb') as f:
            pickle.dump(self.words, f)
        print("✓ Vocabulario guardado en: words.pkl")

        with open('classes.pkl', 'wb') as f:
            pickle.dump(self.classes, f)
        print("✓ Clases guardadas en: classes.pkl")

        with open('intents.pkl', 'wb') as f:
            pickle.dump(self.intents, f)
        print("✓ Intenciones guardadas en: intents.pkl")

    def run_training(self, epochs=200):
        print("=" * 60)
        print("🤖 ENTRENAMIENTO DEL CHATBOT CON KERAS")
        print("=" * 60)

        self.load_intents()
        self.preprocess_data()
        self.create_training_data()
        self.build_model()
        self.train_model(epochs=epochs)
        self.save_model()

        print("\n" + "=" * 60)
        print("✅ ENTRENAMIENTO COMPLETADO EXITOSAMENTE")
        print("=" * 60)
        print("\nArchivos generados:")
        print("  - chatbot_model.keras (modelo entrenado)")
        print("  - words.pkl (vocabulario)")
        print("  - classes.pkl (intenciones)")
        print("  - intents.pkl (datos de intenciones)")
        print("\nPuedes usar estos archivos en tu servidor FastAPI.")


if __name__ == "__main__":
    trainer = ChatbotTrainer()
    trainer.run_training(epochs=200)
