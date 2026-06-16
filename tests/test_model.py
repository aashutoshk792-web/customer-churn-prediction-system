from src.model_utils import load_model


def test_model_loading():

    model, feature_names = load_model()

    assert model is not None

    assert feature_names is not None

    assert len(feature_names) > 0