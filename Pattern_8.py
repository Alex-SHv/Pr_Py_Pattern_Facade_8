class VideoFile:
    def __init__(self, filename):
        self.filename = filename

class OggCompressionCodec:
    def __init__(self):
        self.name = "ogg"

class MPEG4CompressionCodec:
    def __init__(self):
        self.name = "mp4"

class CodecFactory:
    def extract(self, file):
        print(f"Извлечение кодека из {file.filename}")
        return "source_codec"

class BitrateReader:
    def read(self, filename, codec):
        print(f"Чтение файла {filename}")
        return "buffer"

    def convert(self, buffer, codec):
        print(f"Конвертация в {codec.name}")
        return "result_data"

class AudioMixer:
    def fix(self, data):
        print("Исправление аудио")
        return f"fixed_{data}"

class File:
    def __init__(self, result):
        self.result = result
    
    def save(self):
        print(f"Файл сохранен: {self.result}")

# Фасад
class VideoConverter:
    def convert(self, filename, format):
        file = VideoFile(filename)
        source_codec = CodecFactory().extract(file)

        if format == "mp4":
            destination_codec = MPEG4CompressionCodec()
        else:
            destination_codec = OggCompressionCodec()

        reader = BitrateReader()
        buffer = reader.read(filename, source_codec)
        result = reader.convert(buffer, destination_codec)

        final_data = AudioMixer().fix(result)
        return File(final_data)

# Приложение
class Application:
    def main(self):
        convertor = VideoConverter()
        mp4 = convertor.convert("video.ogg", "mp4")
        mp4.save()

if __name__ == "__main__":
    app = Application()
    app.main()