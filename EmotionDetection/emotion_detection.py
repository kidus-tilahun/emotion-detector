"""
Emotion Detection Module
Communicates with the Watson NLP API to analyze text emotions.
"""
import json
import requests

def emotion_detector(text_to_analyze):
    """
    Analyzes the provided text using Watson NLP API and returns emotion scores.
    Handles blank inputs or error status codes gracefully.
    """
    url = (
        'https://sn-watson-emotion.labs.skills.network/'
        'v1/watson.runtime.nlp.v1/NlpService/EmotionPredictor'
    )
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }
    
    # Task 7: Error handling for blank or space-filled inputs
    if not text_to_analyze or not text_to_analyze.strip():
        return {
            'anger': None, 'disgust': None, 'fear': None, 
            'joy': None, 'sadness': None, 'dominant_emotion': None
        }

    response = requests.post(url, json=myobj, headers=headers, timeout=10)
    
    # Task 7: Error handling for bad request status code 400
    if response.status_code == 400:
        return {
            'anger': None, 'disgust': None, 'fear': None, 
            'joy': None, 'sadness': None, 'dominant_emotion': None
        }

    # Task 3: Formatting successful output dictionary
    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        
        anger_score = emotions['anger']
        disgust_score = emotions['disgust']
        fear_score = emotions['fear']
        joy_score = emotions['joy']
        sadness_score = emotions['sadness']
        
        emotion_dict = {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score
        }
        dominant_emotion = max(emotion_dict, key=emotion_dict.get)
        
        return {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score,
            'dominant_emotion': dominant_emotion
        }

    return {
        'anger': None, 'disgust': None, 'fear': None, 
        'joy': None, 'sadness': None, 'dominant_emotion': None
    }