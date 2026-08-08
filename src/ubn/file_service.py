import os
import re
from .config import Config
from thefuzz import process


class FileService:
    def __init__(self):
        self.mentores_cache = self._scan_dir(Config.PHOTOS_MENTORES_DIR)
        self.mentorados_cache = self._scan_dir(Config.PHOTOS_MENTORADOS_DIR)
        self.common_cache = self._scan_dir(Config.PHOTOS_COMMON_DIR)

    def _normalize(self, text: str) -> str:
        # Remove non-alphanumeric, convert to lower
        return re.sub(r"[^a-z0-9]", "", text.lower())

    def _scan_dir(self, directory):
        cache = {}
        if not os.path.exists(directory):
            return cache
        for filename in os.listdir(directory):
            # Keep original name for path mapping, use normalized for keys
            name_only = os.path.splitext(filename)[0]
            cache[name_only] = os.path.join(directory, filename)
        return cache

    def get_photo_path(self, name: str, folder_type: str) -> str:
        if not name:
            return ""

        cache = (
            self.mentores_cache if folder_type == "mentor" else self.mentorados_cache
        )

        from thefuzz import fuzz

        best_match = None
        best_score = 0

        # Look for best fuzzy match
        for key in cache.keys():
            # Use token_set_ratio which is much better for different lengths
            score = fuzz.token_set_ratio(name.lower(), key.lower())

            # Boost if first name matches (crucial for disambiguation)
            if name.split()[0].lower() in key.lower():
                score += 15

            if score > best_score:
                best_score = score
                best_match = key

        # Lowered threshold to accommodate partial name differences
        if best_match and best_score >= 60:
            print(
                f"DEBUG: Selected match for '{name}': '{best_match}' (score: {best_score})"
            )
            return cache[best_match]

        print(f"DEBUG: No suitable fuzzy match for '{name}'. Best score: {best_score}")
        return ""

    def get_common_file_path(self, filename: str) -> str:
        # Normalize filename
        name = self._normalize(os.path.splitext(filename)[0])

        # Search in all caches
        if name in self.common_cache:
            return self.common_cache[name]
        if name in self.mentores_cache:
            return self.mentores_cache[name]
        if name in self.mentorados_cache:
            return self.mentorados_cache[name]

        return ""
