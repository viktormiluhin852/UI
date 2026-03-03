from datetime import datetime
from pathlib import Path
from typing import Optional

import allure


class Tools:
    @staticmethod
    @allure.step("Получить корневую директорию проекта")
    def project_dir() -> Path:
        """
        Возвращает корневую директорию проекта.
        Предполагается, что текущий файл находится в поддиректории `common`.
        """
        return Path(__file__).parent.parent

    @staticmethod
    @allure.step("Получить путь к директории files: {nested_directory}, файл: {filename}")
    def files_dir(
        nested_directory: Optional[str] = None,
        filename: Optional[str] = None,
    ) -> Path:
        """
        Возвращает путь к директории `files` (или её поддиректории).
        Если директория не существует, она создается.
        Если указан `filename`, возвращает полный путь к файлу.
        """
        files_path = Tools.project_dir() / "files"
        if nested_directory:
            files_path = files_path / nested_directory
        files_path.mkdir(parents=True, exist_ok=True)
        if filename:
            return files_path / filename
        return files_path

    @staticmethod
    @allure.step("Получить временную метку")
    def get_timestamp() -> str:
        """
        Возвращает текущую временную метку в формате YYYY-MM-DD_HH-MM-SS.
        """
        return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")