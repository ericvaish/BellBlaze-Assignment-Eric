"""
Text-to-Speech (TTS) Module
Generate natural-sounding dubbed speech in target language using edge-tts.
"""

import asyncio
import edge_tts
import json


# Language to voice mapping for edge-tts
VOICE_MAP = {
    'en': 'en-US-GuyNeural',
    'es': 'es-ES-AlvaroNeural',
    'fr': 'fr-FR-HenriNeural',
    'de': 'de-DE-ConradNeural',
    'it': 'it-IT-DiegoNeural',
    'pt': 'pt-BR-AntonioNeural',
    'ru': 'ru-RU-DmitryNeural',
    'ja': 'ja-JP-KeitaNeural',
    'ko': 'ko-KR-InJoonNeural',
    'zh': 'zh-CN-YunxiNeural',
    'hi': 'hi-IN-MadhurNeural',
    'ar': 'ar-SA-HamedNeural',
    'ta': 'ta-IN-ValluvarNeural',
    'te': 'te-IN-MohanNeural',
    'gu': 'gu-IN-NiranjanNeural',
    'mr': 'mr-IN-ManoharNeural',
    'bn': 'bn-IN-BashkarNeural',
    'ml': 'ml-IN-MidhunNeural',
    'kn': 'kn-IN-GaganNeural',
    'pa': 'pa-IN-GurpreetNeural',
    'tr': 'tr-TR-AhmetNeural',
    'pl': 'pl-PL-MarekNeural',
    'nl': 'nl-NL-MaartenNeural',
    'sv': 'sv-SE-MattiasNeural',
    'da': 'da-DK-JeppeNeural',
    'no': 'nb-NO-FinnNeural',
    'fi': 'fi-FI-HarriNeural',
    'cs': 'cs-CZ-AntoninNeural',
    'el': 'el-GR-NestorasNeural',
    'he': 'he-IL-AvriNeural',
    'th': 'th-TH-NiwatNeural',
    'vi': 'vi-VN-NamMinhNeural',
    'id': 'id-ID-ArdiNeural',
    'ms': 'ms-MY-OsmanNeural',
    'uk': 'uk-UA-OstapNeural',
}


def get_voice_for_language(language_code: str) -> str:
    """
    Get the appropriate voice for a language code.
    
    Args:
        language_code: Two-letter language code
        
    Returns:
        Voice identifier for edge-tts
    """
    # Normalize language code
    lang = language_code.lower().split('-')[0]
    
    if lang in VOICE_MAP:
        return VOICE_MAP[lang]
    
    # Default to English if language not found
    print(f"Warning: No voice found for '{language_code}', using English")
    return VOICE_MAP['en']


async def generate_speech_async(
    segments: list,
    language: str,
    output_file: str
) -> str:
    """
    Generate speech from translated segments asynchronously.
    
    Args:
        segments: List of translated segments
        language: Target language code
        output_file: Path to save audio file
        
    Returns:
        Path to generated audio file
    """
    voice = get_voice_for_language(language)
    
    # Combine all translated text
    full_text = " ".join([
        seg.get('translated_text', seg.get('text', '')) 
        for seg in segments
    ])
    
    # Generate speech
    communicate = edge_tts.Communicate(full_text, voice)
    await communicate.save(output_file)
    
    return output_file


def generate_speech(
    segments: list,
    language: str,
    output_file: str
) -> str:
    """
    Generate speech from translated segments.
    
    Args:
        segments: List of translated segments
        language: Target language code
        output_file: Path to save audio file
        
    Returns:
        Path to generated audio file
    """
    return asyncio.run(generate_speech_async(segments, language, output_file))


def generate_speech_from_file(
    input_file: str,
    output_file: str
) -> str:
    """
    Generate speech from a translation JSON file.
    
    Args:
        input_file: Path to translation JSON file
        output_file: Path to save audio file
        
    Returns:
        Path to generated audio file
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    segments = data.get('segments', [])
    language = data.get('target_language', 'en')
    
    return generate_speech(segments, language, output_file)


async def list_voices():
    """List all available voices."""
    voices = await edge_tts.list_voices()
    for voice in voices:
        print(f"{voice['ShortName']} - {voice['Locale']} - {voice['Gender']}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) >= 2:
        if sys.argv[1] == "--list-voices":
            asyncio.run(list_voices())
        else:
            input_file = sys.argv[1]
            output_file = sys.argv[2] if len(sys.argv) > 2 else "dubbed_audio.mp3"
            
            result = generate_speech_from_file(input_file, output_file)
            print(f"Audio saved to: {result}")
    else:
        print("Usage: python tts_generator.py <translation_file> [output_file]")
        print("       python tts_generator.py --list-voices")

