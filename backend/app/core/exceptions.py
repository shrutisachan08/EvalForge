class EvalForgeError(Exception):
    """Base exception for EvalForge"""
class ProviderError(EvalForgeError):
    """Raised when an LLM provider fails."""                                                                                                                                                                                                                                                                                                                                                            
class ConfigurationError(EvalForgeError):
    """Raised when there is a configuration is invalid"""
     