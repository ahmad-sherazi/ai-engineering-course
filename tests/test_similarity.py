import pytest
from app.rag.similarity import cosine_similarity
import math


def test_cosine_similarity():
    a = [1,0]
    b = [1,0]
    expected = 1.0
    assert math.isclose(cosine_similarity(a, b), expected)

def test_cosine_similarity_orthogonal():
    a = [1,0]
    b = [0,1]
    expected = 0.0
    assert math.isclose(cosine_similarity(a, b), expected)

def test_cosine_similarity_zero_vector():
    a = [0,0]
    b = [1,1]
    expected = 0.0
    assert math.isclose(cosine_similarity(a, b), expected)
