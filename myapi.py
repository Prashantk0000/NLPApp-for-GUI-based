import nlpcloud

class API:
    def __init__(self):
        self.client = nlpcloud.Client(
            "finetuned-llama-3-70b",
            "2d174912370c0c6972ae51e1b89d135d30f38be7",
            gpu=True
        )

    # Fix: lowercase method name
    def summarization_analysis(self, text):
        result = self.client.summarization(text , size="medium")
        return result

    def emotion_analysis(self, text):
        result = self.client.sentiment(text)
        return result

    def ner_analysis(self, text):
        result = self.client.entities(text)
        return result

    def code_analysis(self, text):
        result = self.client.generation(text)
        return result
