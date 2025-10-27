import re
import random
from typing import Tuple, Optional, List, Dict

class RuleService:

    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> List[Dict]:
        return [
            {
                "patterns": [r"\b(hola|hello|hi|hey|buenos dias|buenas tardes)\b"],
                "responses": [
                    "Hola! En que puedo ayudarte hoy?",
                    "Hola! Estoy aqui para responder tus preguntas.",
                    "Hola! Como estas? En que te puedo ayudar?"
                ],
                "name": "saludo"
            },
            {
                "patterns": [r"\b(adios|chao|bye|hasta luego|nos vemos)\b"],
                "responses": [
                    "Hasta luego! Que tengas un excelente dia.",
                    "Adios! Vuelve cuando necesites ayuda.",
                    "Nos vemos! Cuidate mucho."
                ],
                "name": "despedida"
            },
            {
                "patterns": [r"\b(como estas|que tal|how are you)\b"],
                "responses": [
                    "Estoy funcionando perfectamente, gracias por preguntar. Y tu?",
                    "Muy bien! Listo para ayudarte. Como estas tu?",
                    "Excelente, gracias. En que puedo asistirte?"
                ],
                "name": "estado"
            },
            {
                "patterns": [r"\b(nombre|te llamas|quien eres|what's your name)\b"],
                "responses": [
                    "Soy un chatbot basado en reglas. Estoy aqui para ayudarte.",
                    "Me puedes llamar RuleBot, un asistente virtual basado en reglas.",
                    "Soy RuleBot, tu asistente virtual."
                ],
                "name": "identidad"
            },
            {
                "patterns": [r"\b(gracias|thanks|thank you|muchas gracias)\b"],
                "responses": [
                    "De nada! Estoy aqui para ayudarte.",
                    "Con gusto! Si necesitas algo mas, avisame.",
                    "Encantado de ayudar!"
                ],
                "name": "agradecimiento"
            },
            {
                "patterns": [r"\b(clima|tiempo|temperatura|weather)\b"],
                "responses": [
                    "Lo siento, no tengo acceso a informacion del clima en tiempo real.",
                    "No puedo consultar el clima actual, pero puedes usar apps como Weather.com."
                ],
                "name": "clima"
            },
            {
                "patterns": [r"\b(hora|que hora|what time)\b"],
                "responses": [
                    "No tengo acceso al reloj del sistema, pero puedes verificar la hora en tu dispositivo.",
                    "Lo siento, no puedo decirte la hora exacta. Verifica tu reloj o dispositivo."
                ],
                "name": "hora"
            },
            {
                "patterns": [r"\b(ayuda|help|auxilio|que puedes hacer)\b"],
                "responses": [
                    "Puedo responder preguntas basicas. Intenta preguntarme sobre: saludos, despedidas, como estoy, mi nombre.",
                    "Estoy aqui para ayudarte con conversaciones basicas. Preguntame lo que necesites.",
                    "Puedo ayudarte con informacion general y mantener una conversacion basica contigo."
                ],
                "name": "ayuda"
            },
            {
                "patterns": [r"\b(edad|anos tienes|cuantos anos|how old)\b"],
                "responses": [
                    "Soy un programa de computadora, asi que no tengo edad como los humanos.",
                    "Acabo de nacer cada vez que me inicias. Siempre soy nuevo.",
                    "No tengo edad, soy intemporal."
                ],
                "name": "edad"
            },
            {
                "patterns": [r"\b(chiste|joke|hazme reir|cuentame algo gracioso)\b"],
                "responses": [
                    "Por que los programadores prefieren el modo oscuro? Porque la luz atrae bugs.",
                    "Cual es el colmo de un chatbot? Que le fallen las palabras.",
                    "Hay 10 tipos de personas: las que entienden binario y las que no."
                ],
                "name": "chiste"
            }
        ]

    def find_matching_rule(self, text: str) -> Tuple[Optional[str], Optional[str]]:
        text_lower = text.lower()

        for rule in self.rules:
            for pattern in rule["patterns"]:
                if re.search(pattern, text_lower, re.IGNORECASE):
                    response = random.choice(rule["responses"])
                    return response, rule["name"]

        return None, None

    def get_default_response(self) -> str:
        default_responses = [
            "Interesante. Cuentame mas sobre eso.",
            "No estoy seguro de como responder a eso. Puedes reformular tu pregunta?",
            "Hmm, no tengo una respuesta especifica para eso. En que mas puedo ayudarte?",
            "No entiendo del todo. Podrias ser mas especifico?",
            "Eso esta fuera de mi conocimiento actual. Intenta preguntarme algo mas."
        ]
        return random.choice(default_responses)

    def get_rules_info(self) -> Dict:
        return {
            "total_rules": len(self.rules),
            "rules": [
                {"name": rule["name"], "pattern_count": len(rule["patterns"])}
                for rule in self.rules
            ]
        }
