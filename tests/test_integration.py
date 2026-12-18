import networkx as nx
from unittest.mock import patch, Mock
from src.cfg_builder import CFGBuilder
from src.analyzer import Analyzer
from src.reporter import Reporter


@patch('src.cfg_builder.networkx.DiGraph')
def test_integration(mock_graph: Mock) -> None:
    source_code = 'mocked_source_code'
    builder = CFGBuilder(source_code)
    analyzer = Analyzer(builder.get_graph())
    reporter = Reporter(analyzer.get_dead_code(), analyzer.get_memory_leaks())
    report = reporter.generate_report()
    expected_report = 'Dead Code:
-----------------


Memory Leaks:
-----------------

'
    assert report == expected_report