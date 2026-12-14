import ffmpeg
import os

def embed_subtitles(video_path, srt_path):
    output_path = os.path.splitext(video_path)[0] + '_subtitled.mp4'
    # Escape Windows backslashes and drive-letter colons for FFmpeg's subtitles filter
    escaped_srt = (
        os.path.abspath(srt_path)
        .replace('\\', '/')
        .replace(':', '\\:')
        .replace("'", "\\'")
    )
    (
        ffmpeg
        .input(video_path)
        .output(
            output_path,
            vf=f"subtitles='{escaped_srt}'",
            **{'c:v': 'libx264', 'c:a': 'copy'}
        )
        .overwrite_output()
        .run()
    )
    return output_path