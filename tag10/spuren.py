from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor


def einrichten():
    """Schickt Spuren an die Adresse aus OTEL_EXPORTER_OTLP_ENDPOINT, unter dem Namen aus OTEL_SERVICE_NAME."""
    anbieter = TracerProvider()
    anbieter.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
    trace.set_tracer_provider(anbieter)
    return trace.get_tracer("werkstatt")
