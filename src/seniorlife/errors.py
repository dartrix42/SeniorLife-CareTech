class ErrorSeniorLife(Exception):
    """Error base del domini."""


class ErrorEstat(ErrorSeniorLife):
    """Operació no permesa en l'estat actual del perfil."""


class ErrorConsentiment(ErrorSeniorLife):
    """No hi ha consentiment explícit de l'usuari."""


class ErrorValidacio(ErrorSeniorLife):
    """Dades invàlides o incompatibles."""


class NoTrobat(ErrorSeniorLife):
    """L'entitat demanada no existeix."""
