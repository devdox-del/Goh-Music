"""
Music processor for Goh Music
"""

import os
from typing import Dict, List, Optional
from pydub import AudioSegment
from .effects import AVAILABLE_EFFECTS, get_effect_function, MAX_EFFECTS


class MusicProcessor:
    """Процессор музыки с ограничением на 3 эффекта"""
    
    def __init__(self):
        self._effects = list(AVAILABLE_EFFECTS.keys())
    
    def get_available_effects(self):
        """Возвращает список доступных эффектов"""
        return AVAILABLE_EFFECTS.copy()
    
    def validate_effect(self, effect_name: str) -> bool:
        """Проверяет, доступен ли эффект"""
        return effect_name in self._effects
    
    def process_audio(self, input_path: str, output_path: str, effect_name: str) -> bool:
        """
        Обрабатывает аудио файл с выбранным эффектом

        Args:
            input_path: путь к входному MP3 файлу
            output_path: путь для сохранения результата
            effect_name: название эффекта из AVAILABLE_EFFECTS

        Returns:
            True если успешно, False если ошибка
        """
        if not self.validate_effect(effect_name):
            raise ValueError(f"Эффект '{effect_name}' недоступен. Доступны только: {', '.join(self._effects)}")

        # Проверяем существование файла
        if not os.path.exists(input_path):
            print(f"Ошибка: файл '{input_path}' не найден")
            return False

        try:
            # Загружаем аудио
            audio = AudioSegment.from_mp3(input_path)

            # Проверяем длительность
            if len(audio) < 10:
                print(f"Ошибка: аудио слишком короткое ({len(audio)} мс)")
                return False

            # Применяем эффект
            effect_func = get_effect_function(effect_name)
            processed_audio = effect_func(audio)

            # Сохраняем результат
            processed_audio.export(output_path, format="mp3", codec="libmp3lame")

            return True
        except FileNotFoundError as e:
            print(f"Ошибка: файл не найден - {e}")
            return False
        except PermissionError as e:
            print(f"Ошибка: нет доступа к файлу - {e}")
            return False
        except Exception as e:
            print(f"Ошибка обработки эффектом '{effect_name}': {type(e).__name__}: {e}")
            print("Попробуйте выбрать другой эффект или проверить формат файла")
            return False
    
    def get_audio_info(self, file_path: str) -> Optional[Dict]:
        """
        Получает информацию об аудиофайле

        Args:
            file_path: путь к аудиофайлу

        Returns:
            Словарь с информацией о файле или None если ошибка
        
        Пример:
            >>> processor.get_audio_info("music.mp3")
            {
                'duration_seconds': 180.5,
                'duration_formatted': '03:00',
                'channels': 2,
                'sample_rate': 44100,
                'frame_rate': 44100,
                'bitrate': 128
            }
        """
        if not os.path.exists(file_path):
            print(f"Ошибка: файл '{file_path}' не найден")
            return None

        try:
            audio = AudioSegment.from_file(file_path)
            
            duration_seconds = len(audio) / 1000
            minutes = int(duration_seconds // 60)
            seconds = int(duration_seconds % 60)
            
            return {
                "duration_seconds": round(duration_seconds, 2),
                "duration_formatted": f"{minutes:02d}:{seconds:02d}",
                "channels": audio.channels,
                "sample_rate": audio.frame_rate,
                "frame_rate": audio.frame_rate,
                "bitrate": audio.frame_width * 8,
                "file_size_bytes": os.path.getsize(file_path)
            }
        except Exception as e:
            print(f"Ошибка получения информации: {e}")
            return None

    def batch_process(self, input_files: List[str], output_dir: str, effect_name: str, 
                      prefix: str = "processed_") -> Dict[str, bool]:
        """
        Пакетная обработка нескольких аудиофайлов

        Args:
            input_files: список путей к аудиофайлам
            output_dir: директория для сохранения результатов
            effect_name: название эффекта
            prefix: префикс для имён выходных файлов

        Returns:
            Словарь {путь_к_файлу: успех (True/False)}
        
        Пример:
            >>> files = ["song1.mp3", "song2.mp3", "song3.mp3"]
            >>> results = processor.batch_process(files, "output/", "reverb")
            >>> print(f"Обработано: {sum(results.values())}/{len(results)}")
        """
        if not self.validate_effect(effect_name):
            raise ValueError(f"Эффект '{effect_name}' недоступен")

        # Создаём выходную директорию если нет
        os.makedirs(output_dir, exist_ok=True)

        results = {}
        
        print(f"\n=== Пакетная обработка: {len(input_files)} файлов ===")
        print(f"Эффект: {effect_name}")
        print(f"Выходная директория: {output_dir}\n")

        for i, input_file in enumerate(input_files, 1):
            filename = os.path.basename(input_file)
            name, ext = os.path.splitext(filename)
            output_file = os.path.join(output_dir, f"{prefix}{name}_{effect_name}{ext}")

            print(f"[{i}/{len(input_files)}] Обработка: {filename}...")
            
            success = self.process_audio(input_file, output_file, effect_name)
            results[input_file] = success
            
            status = "✓" if success else "✗"
            print(f"  {status} {filename} -> {os.path.basename(output_file)}")

        # Статистика
        successful = sum(results.values())
        total = len(results)
        print(f"\n=== Готово: {successful}/{total} файлов успешно ===\n")

        return results

    def preview_effect(self, input_path: str, effect_name: str, 
                       duration: int = 10) -> Optional[str]:
        """
        Создаёт быстрое превью эффекта на первом фрагменте аудио

        Args:
            input_path: путь к аудиофайлу
            effect_name: название эффекта
            duration: длительность превью в секундах (по умолчанию 10)

        Returns:
            Путь к файлу превью или None если ошибка
        
        Пример:
            >>> preview_file = processor.preview_effect("long_song.mp3", "reverb")
            >>> if preview_file:
            ...     print(f"Превью создано: {preview_file}")
        """
        if not self.validate_effect(effect_name):
            raise ValueError(f"Эффект '{effect_name}' недоступен")

        if not os.path.exists(input_path):
            print(f"Ошибка: файл '{input_path}' не найден")
            return None

        try:
            # Загружаем аудио
            audio = AudioSegment.from_mp3(input_path)
            
            # Берём первый фрагмент
            duration_ms = duration * 1000
            preview_audio = audio[:duration_ms]
            
            if len(preview_audio) < 10:
                print("Ошибка: аудио слишком короткое для превью")
                return None

            # Применяем эффект
            effect_func = get_effect_function(effect_name)
            processed_audio = effect_func(preview_audio)
            
            # Сохраняем превью
            dir_name = os.path.dirname(input_path)
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            preview_path = os.path.join(dir_name, f"{base_name}_preview_{effect_name}.mp3")
            
            processed_audio.export(preview_path, format="mp3", codec="libmp3lame")
            
            print(f"✓ Превью создано: {preview_path} ({duration} сек)")
            return preview_path
            
        except Exception as e:
            print(f"Ошибка создания превью: {type(e).__name__}: {e}")
            return None

    def add_custom_effect(self, *args, **kwargs):
        """Блокирует добавление новых эффектов"""
        raise NotImplementedError(
            f"Нельзя добавить больше эффектов! Максимум {MAX_EFFECTS} эффекта доступно в этой версии."
        )
