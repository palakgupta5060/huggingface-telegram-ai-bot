from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

print("Loading TinyLlama...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME
)

chatbot = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer
)

print("TinyLlama Loaded!")
# Image Captioning Pipeline
print("Loading Image Captioning model...")

image_captioner = pipeline(
    "image-to-text",
    model="Salesforce/blip-image-captioning-base"
)

print("Image Captioning model loaded!")
# Speech-to-Text Pipeline
print("Loading Speech-to-Text model...")

speech_recognizer = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny"
)

print("Speech-to-Text model loaded!")