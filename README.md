# fruit-defect-inspector

### Simulated production line fruit quality inspection system.
A simulated fruit defect inspection pipeline that represents a realistic production-line ML system. The system will ingest fruit images through a local API, run a computer vision model to classify or detect defects, use LLM-based agents to explain inspection findings and support accept/reject/manual-review decisions, and expose operational and model-quality metrics through Prometheus and Grafana. The initial version will focus on citrus fruit defect classification, with future extension to object detection and more advanced agent-based monitoring.

- *Defect classes*: For the first version I focused on the following defect classes:
    - **healthy**  
    - **bruise** 
    - **rot**
    - **discoloration** 
    - **surface damage** 
    - **mold**

## Objective
    The simulated factory wants to:
    1. Reduce manual inspection workload.
    2. detect defects in fruits to ensure quality.
    3. Route uncertain cases to human inspectors for review.
    4. Explain decisions to operators.
    5. Monitor production quality over time.

    Each item will be classified as (triaged into):
    - **ACCEPT**: No visible defects, meets quality standards.
    - **REJECT**: Visible defects such as bruises, mold, or discoloration
    - **MANUAL_REVIEW**: Uncertain cases where the model is not confident, requiring human inspection.


# Main system components
| Component                   | Purpose                                              |
| --------------------------- | ---------------------------------------------------- |
| **Simulated data producer** | Mimics a factory camera sending product images       |
| **Inference API**           | Receives images and returns defect predictions       |
| **Computer vision model**   | Detects or classifies defects                        |
| **LLM agent layer**         | Explains results, summarizes batches, flags concerns |
| **Monitoring stack**        | Tracks performance using Prometheus + Grafana        |


## MVP Scope
The MVP should include:
    - FastAPI /inspect endpoint
    - Simulated producer sending fruit images
    - Baseline classification model
    - Structured prediction output
    - Simple LLM explanation agent
    - Prometheus metrics endpoint
    - Grafana dashboard
    - MLflow experiment tracking
    - Docker Compose setup
    - README with architecture and demo instructions