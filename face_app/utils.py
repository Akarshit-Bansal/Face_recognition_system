from typing import Any, BinaryIO, cast

try:
    import face_recognition as _fr  # type: ignore[import]
    FACE_RECOGNITION_AVAILABLE = True
except ImportError:
    _fr = None  # type: ignore[assignment]
    FACE_RECOGNITION_AVAILABLE = False


def get_face_encoding(image_path: str) -> Any:
    if not FACE_RECOGNITION_AVAILABLE:
        return None
    fr = cast(Any, _fr)
    image = fr.load_image_file(image_path)
    encodings = fr.face_encodings(image)
    return encodings[0] if encodings else None


def get_face_encoding_file(image_file: BinaryIO) -> Any:
    if not FACE_RECOGNITION_AVAILABLE:
        return None
    fr = cast(Any, _fr)
    image_file.seek(0)
    image = fr.load_image_file(image_file)
    encodings = fr.face_encodings(image)
    return encodings[0] if encodings else None


def compare_faces(known_encoding: Any, uploaded_encoding: Any) -> bool:
    if not FACE_RECOGNITION_AVAILABLE or known_encoding is None or uploaded_encoding is None:
        return False
    fr = cast(Any, _fr)
    return fr.compare_faces([known_encoding], uploaded_encoding)[0]


def is_face_recognition_available() -> bool:
    return FACE_RECOGNITION_AVAILABLE
