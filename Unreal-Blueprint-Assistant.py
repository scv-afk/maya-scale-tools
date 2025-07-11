# Importa la biblioteca de Hugging Face
from transformers import pipeline

# Carga el modelo Unreal-Blueprint-Assistant
model_name = "blueprintninja/Unreal-Blueprint-Assistant"
blueprint_assistant = pipeline("text-generation", model=model_name)

# Define un prompt (pregunta o instrucción)
prompt = "How do I create a new Blueprint in Unreal Engine?"

# Genera una respuesta usando el modelo
response = blueprint_assistant(prompt, max_length=100)

# Muestra la respuesta generada
print("Respuesta del modelo:")
print(response[0]['generated_text'])