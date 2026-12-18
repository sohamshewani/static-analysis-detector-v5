from unittest.mock import patch, Mock
from src.analyzer import Analyzer


@patch('src.analyzer.networkx.DiGraph')
def test_detect_dead_code(mock_graph: Mock) -> None:
    analyzer = Analyzer(mock_graph)
    analyzer.detect_dead_code()
    assert hasattr(analyzer, 'dead_code')
    assert isinstance(analyzer.dead_code, set)

@patch('src.analyzer.networkx.DiGraph')
def test_detect_memory_leaks(mock_graph: Mock) -> None:
    analyzer = Analyzer(mock_graph)
    analyzer.detect_memory_leaks()
    assert hasattr(analyzer, 'memory_leaks')
    assert isinstance(analyzer.memory_leaks, set)