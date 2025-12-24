from .. import loader, utils
import asyncio

@loader.tds
class NkResponder(loader.Module):
    """Ответ на нк123 с задержкой"""
    strings = {"name": "NkResponder"}
    
    def __init__(self):
        self.config = loader.ModuleConfig(
            loader.ConfigValue(
                "delay",
                5.0,
                lambda: "Задержка перед ответом (секунды)",
                validator=loader.validators.Float(minimum=0, maximum=10)
            )
        )

    async def watcher(self, message):
        if not hasattr(message, "text"):
            return
            
        # Проверяем наличие слова "нк123" в любом регистре
        if "нк123" in message.text.lower():
            # Не отвечаем на свои сообщения
            if message.out:
                return
            
            # Задержка перед ответом (чтобы избежать спама)
            await asyncio.sleep(self.config["delay"])
                
            # Отвечаем с привязкой к сообщению
            await message.reply("перевод вб")