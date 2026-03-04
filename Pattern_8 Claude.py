"""
Патерн Фасад — реалізація на Python.
"""

from __future__ import annotations
from pathlib import Path


# ---------------------------------------------------------------------------
# "Сторонній фреймворк" — спрощені класи (об'єднані кодеки + читач)
# ---------------------------------------------------------------------------

class VideoFile:
    """Представляє вхідний відеофайл."""

    def __init__(self, filename: str) -> None:
        self.filename = filename
        self.codec_type: str = Path(filename).suffix.lstrip(".")


class Codec:
    """Універсальний кодек — замінює OggCompressionCodec та MPEG4CompressionCodec."""

    SUPPORTED = {"ogg", "mp4"}

    def __init__(self, fmt: str) -> None:
        if fmt not in self.SUPPORTED:
            raise ValueError(f"Непідтримуваний формат: {fmt!r}")
        self.type = fmt

    def __repr__(self) -> str:
        return f"Codec({self.type})"

    @classmethod
    def from_file(cls, file: VideoFile) -> Codec:
        """Фабричний метод — замінює CodecFactory."""
        return cls(file.codec_type)


class BitrateReader:
    """Читає та конвертує потік із заданим бітрейтом."""

    @staticmethod
    def read(filename: str, codec: Codec) -> bytes:
        return b"<raw_video_buffer>"

    @staticmethod
    def convert(buffer: bytes, codec: Codec) -> bytes:
        return buffer + f"[encoded:{codec.type}]".encode()


class AudioMixer:
    """Виправляє аудіодоріжку після перекодування."""

    def fix(self, result: bytes) -> bytes:
        return result + b"[audio_fixed]"


# ---------------------------------------------------------------------------
# Клас-Фасад — простий інтерфейс для роботи зі складним фреймворком
# ---------------------------------------------------------------------------

class VideoConverter:
    """
    Фасад: приховує складність фреймворку конвертації відео.

    Якщо ви вирішите замінити фреймворк — достатньо переписати
    лише цей клас; решта програми залишиться незмінною.
    """

    def convert(self, filename: str, fmt: str) -> Path:
        """
        Конвертує відеофайл у заданий формат.

        :param filename: Шлях до вхідного файлу.
        :param fmt:      Цільовий формат («mp4» або «ogg»).
        :return:         Шлях до збереженого вихідного файлу.
        """
        file = VideoFile(filename)
        source_codec = Codec.from_file(file)
        destination_codec = Codec(fmt)

        buffer = BitrateReader.read(filename, source_codec)
        result = BitrateReader.convert(buffer, destination_codec)
        result = AudioMixer().fix(result)

        output_path = Path(filename).with_suffix(f".{fmt}")
        output_path.write_bytes(result)
        return output_path


# ---------------------------------------------------------------------------
# Клієнтський код
# ---------------------------------------------------------------------------

class Application:
    def main(self) -> None:
        converter = VideoConverter()
        mp4_file = converter.convert("funny-cats-video.ogg", "mp4")
        print(f"Готово: {mp4_file} ({mp4_file.stat().st_size} байт)")


if __name__ == "__main__":
    Application().main()