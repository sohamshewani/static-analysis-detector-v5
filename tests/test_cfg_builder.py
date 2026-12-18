import networkx as nx
from unittest.mock import patch, Mock
from src.cfg_builder import CFGBuilder


def test_construct_graph(mock_graph: nx.DiGraph) -> None:
    source_code = 'mocked_source_code'
    builder = CFGBuilder(source_code)
    assert builder.get_graph() == mock_graph

@patch('src.cfg_builder.networkx.DiGraph')
def test_label_nodes(mock_graph: Mock) -> None:
    source_code = 'mocked_source_code'
    builder = CFGBuilder(source_code)
    builder.get_graph().nodes = {'node1', 'node2'}
    builder._label_nodes()
    assert 'node1' in builder.get_graph().nodes
    assert 'node2' in builder.get_graph().nodes