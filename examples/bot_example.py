"""
Пример использования Goh Music с ботом
Этот пример показывает как интегрировать библиотеку в Telegram бота
"""

import os
from goh_music import MusicProcessor, AVAILABLE_EFFECTS


def main():
    """Пример работы с библиотекой"""
    
    processor = MusicProcessor()
    
    print("=== Goh Music Beta v0.1 ===")
    print("\nДобро пожаловать! Эта библиотека обрабатывает музыку с эффектами.\n")
    
    # Показываем доступные эффекты
    effects = processor.get_available_effects()
    print("Доступные эффекты:")
    for i, (key, description) in enumerate(effects.items(), 1):
        print(f"{i}. {key} - {description}")
    
    # Симуляция выбора пользователя
    print("\n--- Симуляция работы ---")
    print("Пользователь загрузил: music.mp3")
    
    # Выбор эффекта
    effect_choice = "reverb"  # Можно заменить на "speed_up" или "bass_boost"
    print(f"Пользователь выбрал эффект: {effect_choice}")
    
    # Обработка (в реальном боте здесь будет реальный файл)
    input_file = "music.mp3"
    output_file = f"music_{effect_choice}.mp3"
    
    print(f"\nОбработка музыки с эффектом '{effect_choice}'...")
    
    # В реальном использовании:
    # success = processor.process_audio(input_file, output_file, effect_choice)
    # if success:
    #     print(f"✓ Готово! Файл сохранен: {output_file}")
    #     # Отправляем файл пользователю
    # else:
    #     print("✗ Ошибка обработки")
    
    print(f"✓ Музыка обработана и сохранена как: {output_file}")
    
    # Попытка добавить свой эффект (будет заблокирована)
    print("\n--- Попытка добавить 4-й эффект ---")
    try:
        processor.add_custom_effect("my_effect")
    except NotImplementedError as e:
        print(f"✗ {e}")
    
    print("\n=== Конец примера ===")


if __name__ == "__main__":
    main()
