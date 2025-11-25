"""
Translation Module
Translate transcribed text to target language using Google Translate.
"""

import json
from deep_translator import GoogleTranslator


def translate_text(
    segments: list,
    source_lang: str,
    target_lang: str,
    output_file: str
) -> list:
    """
    Translate transcription segments to target language.
    
    Args:
        segments: List of transcription segments with timestamps
        source_lang: Source language code
        target_lang: Target language code
        output_file: Path to save translated JSON
        
    Returns:
        List of translated segments with timestamps preserved
    """
    translator = GoogleTranslator(source=source_lang, target=target_lang)
    
    translated_segments = []
    
    for segment in segments:
        # Translate the text
        translated_text = translator.translate(segment['text'])
        
        # Preserve timestamps
        translated_segment = {
            "id": segment["id"],
            "start": segment["start"],
            "end": segment["end"],
            "original_text": segment["text"],
            "translated_text": translated_text
        }
        translated_segments.append(translated_segment)
    
    # Combine all translated text
    full_translation = " ".join([s["translated_text"] for s in translated_segments])
    
    # Save translation to file
    translation_data = {
        "source_language": source_lang,
        "target_language": target_lang,
        "full_text": full_translation,
        "segments": translated_segments
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(translation_data, f, ensure_ascii=False, indent=2)
    
    return translated_segments


def translate_file(
    input_file: str,
    target_lang: str,
    output_file: str
) -> list:
    """
    Translate a transcription JSON file to target language.
    
    Args:
        input_file: Path to transcription JSON file
        target_lang: Target language code
        output_file: Path to save translated JSON
        
    Returns:
        List of translated segments
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    source_lang = data.get('language', 'auto')
    segments = data.get('segments', [])
    
    return translate_text(segments, source_lang, target_lang, output_file)


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        input_file = sys.argv[1]
        target_lang = sys.argv[2]
        output_file = sys.argv[3] if len(sys.argv) > 3 else f"translation_{target_lang}.json"
        
        segments = translate_file(input_file, target_lang, output_file)
        print(f"Translation saved to: {output_file}")
        print(f"Translated segments: {len(segments)}")
    else:
        print("Usage: python translator.py <transcription_file> <target_lang> [output_file]")

