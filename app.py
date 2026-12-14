import PySimpleGUI as sg
import os

from utils.transcriber import transcribe_audio
from utils.embed import embed_subtitles

def main():
    sg.theme('LightBlue')
    layout = [
        [sg.Text('Video File'), sg.Input(key='-VIDEO-'), sg.FileBrowse()],
        [sg.Text('Language'), sg.Combo(values=['en', 'es', 'fr', 'de', 'zh'], default_value='en', key='-LANG-')],
        [sg.Button('Generate Subtitles'), sg.Button('Exit')]
    ]
    window = sg.Window('Intelligent Subtitle Generator', layout)

    while True:
        event, values = window.read()
        if event in (sg.WINDOW_CLOSED, 'Exit'):
            break
        if event == 'Generate Subtitles':
            video_path = values['-VIDEO-']
            language = values['-LANG-']
            if not video_path or not os.path.exists(video_path):
                sg.popup('Please select a valid video file.')
                continue
            sg.popup_quick_message('Processing...', auto_close=True, non_blocking=True)
            try:
                srt_path = transcribe_audio(video_path, language)
                output_video = embed_subtitles(video_path, srt_path)
                sg.popup(f'Subtitles generated and embedded!\n\nSRT file: {srt_path}\nSubtitled video: {output_video}')
            except Exception as e:
                sg.popup(f'Error: {str(e)}')
    window.close()

if __name__ == "__main__":
    main()