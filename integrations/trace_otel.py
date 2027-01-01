"""OpenTelemetry real local span exporter; optional Langfuse cloud initialization."""
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.sampling import ALWAYS_ON
from opentelemetry.sdk.trace.export import SimpleSpanProcessor,ConsoleSpanExporter
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

def run_local(exporter=None):
    exporter=exporter or InMemorySpanExporter();provider=TracerProvider(sampler=ALWAYS_ON);provider.add_span_processor(SimpleSpanProcessor(exporter));tracer=provider.get_tracer('agentlab')
    with tracer.start_as_current_span('run') as root:
        root.set_attribute('run.id','synthetic-run')
        with tracer.start_as_current_span('retrieve') as span:span.set_attribute('result.count',2)
        with tracer.start_as_current_span('validate') as span:span.set_attribute('approved',True)
    provider.force_flush()
    spans=tuple(exporter.get_finished_spans()) if hasattr(exporter,"get_finished_spans") else ()
    provider.shutdown();return spans

def langfuse_live():
    import os
    if not all(os.getenv(x) for x in ['LANGFUSE_PUBLIC_KEY','LANGFUSE_SECRET_KEY']):raise RuntimeError('Langfuse credentials required')
    from langfuse import get_client
    client=get_client()
    with client.start_as_current_observation(as_type='span',name='lab-demo') as span:
        span.update(input={'fixture':True},output={'result':'ok'})
    client.flush()
