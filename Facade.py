# --- Сложные классы стороннего фреймворка ---

class VideoFile:
    def __init__(self, filename):
        self.filename = filename

class OggCompressionCodec:
    def __init__(self):
        self.type = "ogg"

class MPEG4CompressionCodec:
    def __init__(self):
        self.type = "mp4"

class CodecFactory:
    def extract(self, file):
        print("CodecFactory: Извлечение кодека")
        return "source_codec"

class BitrateReader:
    def read(self, filename, codec):
        print(f"BitrateReader: Чтение файла {filename}")
        return "raw_buffer"

    def convert(self, buffer, codec):
        print(f"BitrateReader: Конвертация в {codec.type}")
        return "converted_data"

class AudioMixer:
    def fix(self, result):
        print("AudioMixer: Исправление звука")
        return "final_data"

class File:
    def __init__(self, data):
        self.data = data
    
    def save(self):
        print("File: Результат сохранен.")

# ФАСАД 

class VideoConverter:
    def convert(self, filename: str, format: str) -> File:
        file = VideoFile(filename)
        
        factory = CodecFactory()
        source_codec = factory.extract(file)
        
        if format == "mp4":
            destination_codec = MPEG4CompressionCodec()
        else:
            destination_codec = OggCompressionCodec()
            
        reader = BitrateReader()
        buffer = reader.read(filename, source_codec)
        result = reader.convert(buffer, destination_codec)
        
        mixer = AudioMixer()
        result = mixer.fix(result)
        
        return File(result)

class Application:
    def main(self):
        converter = VideoConverter()
        mp4 = converter.convert("video.ogg", "mp4")
        mp4.save()

if __name__ == "__main__":
    app = Application()
    app.main()