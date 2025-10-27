import pickle
import random
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from tensorflow import keras
from typing import Tuple, List
import os

class KerasService:

    def __init__(self, model_dir='ml_model'):
        self.lemmatizer = WordNetLemmatizer()
        self.model_dir = model_dir
        self.ignore_chars = ['?', '!', '.', ',']

        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)

        try:
            nltk.data.find('corpora/wordnet')
        except LookupError:
            nltk.download('wordnet', quiet=True)

        try:
            nltk.data.find('corpora/omw-1.4')
        except LookupError:
            nltk.download('omw-1.4', quiet=True)

        self.load_model()

    def load_model(self):
        try:
            print("Cargando modelo de Keras...")

            model_path = os.path.join(self.model_dir, 'chatbot_model.keras')
            self.model = keras.models.load_model(model_path)
            print(f"Modelo cargado desde {model_path}")

            words_path = os.path.join(self.model_dir, 'words.pkl')
            with open(words_path, 'rb') as f:
                self.words = pickle.load(f)
            print(f"Vocabulario cargado: {len(self.words)} palabras")

            classes_path = os.path.join(self.model_dir, 'classes.pkl')
            with open(classes_path, 'rb') as f:
                self.classes = pickle.load(f)
            print(f"Clases cargadas: {len(self.classes)} intenciones")

            intents_path = os.path.join(self.model_dir, 'intents.pkl')
            with open(intents_path, 'rb') as f:
                self.intents = pickle.load(f)
            print(f"Intenciones cargadas")

            print("Modelo listo para usar\n")

        except FileNotFoundError as e:
            raise Exception(
                f"Error: No se encontraron los archivos del modelo. "
                f"Por favor, ejecuta train_model.py primero. Detalle: {str(e)}"
            )
        except Exception as e:
            raise Exception(f"Error al cargar el modelo: {str(e)}")

    def clean_up_sentence(self, sentence: str) -> List[str]:
        sentence_words = nltk.word_tokenize(sentence.lower())
        sentence_words = [
            self.lemmatizer.lemmatize(word)
            for word in sentence_words
            if word not in self.ignore_chars
        ]
        return sentence_words

    def bag_of_words(self, sentence: str) -> np.ndarray:
        sentence_words = self.clean_up_sentence(sentence)
        bag = [0] * len(self.words)

        for w in sentence_words:
            for i, word in enumerate(self.words):
                if word == w:
                    bag[i] = 1

        return np.array(bag)

    def predict_intent(self, message: str) -> Tuple[str, float]:
        bow = self.bag_of_words(message)
        predictions = self.model.predict(np.array([bow]), verbose=0)[0]
        max_index = np.argmax(predictions)
        intent = self.classes[max_index]
        confidence = float(predictions[max_index])

        return intent, confidence

    def get_response(self, message: str, confidence_threshold: float = 0.7) -> Tuple[str, str, float]:
        intent, confidence = self.predict_intent(message)

        if confidence < confidence_threshold:
            return (
                "Lo siento, no estoy seguro de como responder a eso. Puedes reformular tu pregunta?",
                "unknown",
                confidence
            )

        for intent_data in self.intents['intents']:
            if intent_data['tag'] == intent:
                response = random.choice(intent_data['responses'])
                return response, intent, confidence

        return (
            "Hmm, no tengo una respuesta para eso.",
            intent,
            confidence
        )

    def get_model_info(self) -> dict:
        return {
            "name": "KerasBot",
            "type": "Neural Network (Keras/TensorFlow)",
            "vocabulary_size": len(self.words),
            "num_intents": len(self.classes),
            "intents": self.classes,
            "status": "loaded"
        }
