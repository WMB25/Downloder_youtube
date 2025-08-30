from pytubefix import YouTube
from pytubefix.cli import on_progress
from pathlib import Path

def download_video(url, output_path):
    yt = YouTube(url, on_progress_callback=on_progress)
    stream = yt.streams.get_highest_resolution()
    output_path = Path(output_path)
    output_path.mkdir(parents=True, exist_ok=True)
    stream.download(output_path=str(output_path))
    print(f"Downloaded: {yt.title} to {output_path}")
    return output_path / stream.default_filename

if __name__ == "__main__":
    video_url = input("Coloque o URL do YouTube: ")
    output_directory = input("Coloque o caminho da pasta que para salvar: ")
    download_video(video_url, output_directory)