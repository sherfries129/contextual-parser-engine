# contextual-parser-engine

A unified framework for inferring structured data from complex textual, image, and system inputs through cognitive processing and rigorous testing.

The `contextual-parser-engine` is an advanced system designed to handle and synthesize complex multimodal inputs. It functions as a cohesive framework that utilizes cognitive processing to infer structured data from diverse sources, including text, images, and system state. The system is built upon modular components for data retrieval, context compression, skeletal rendering, and rigorous validation methods, ensuring high accuracy and consistency in data extraction.

## Features

*   **Multimodal Input Handling:** Processes complex inputs derived from text, images, and system state data.
*   **Cognitive Processing:** Employs specialized processing modules (such as `cognitive_noise_pruner`) to filter noise and enhance contextual understanding before structuring output.
*   **Structured Data Inference:** Generates organized, actionable data based on complex contextual premises.
*   **API Integrations:** Includes modular API endpoints for various engagement flows (e.g., AI-driven parsing via `claude_parser`, automated engagement via `mastodon_auto_engage`).
*   **Rigorous Testing and Validation:** Features extensive test suites designed to verify model reliability, state integrity, and system performance across various data types.
*   **Data Management:** Includes mechanisms for managing system manifests (`atlas_manifest.json`), handling authentication (`auth_config.json`), defining data specifications (`spec_metadata.json`), and managing component knowledge (`glyph_corpus_builder`).

## Architecture

The system is organized into core components responsible for ingestion, processing, context management, and verification.

### Core Modules
Modules within `src/core/` handle the foundational operations of context management and data inference:
*   **`skeleton_renderer.py`** and **`glyph_corpus_builder.py`** for structural representation and knowledge base management.
*   **`key_manager.py`** for secure context and access control management.
*   **`domain_models.py`** defining the structure for all inferred data.
*   **`system_info.py`** to contextualize outputs using real-time system information.
*   **`cognitive_noise_pruner.py`** for active noise reduction in context streams.

### Data Pipeline and Utilities
The extraction and utility features allow the framework to process data efficiently:
*   **`extraction_pipeline.py`**: The central workflow managing data extraction.
*   **`compress_context.py`**: Manages efficient context reduction.
*   **Data Fetching:** The system interfaces with external sources through methods like **`data_fetcher.py`** and functions manipulating PDF/image information via **`pdf_image_utilities.py`**.
*   **Quantization Utilities:** **`quantization_utils.py`** handles data normalization for processing.

### Interfaces
External interaction and automated engagement capabilities are managed through API modules and orchestration tools:
*   **API Endpoints:** **`claude_parser.py`** for utilizing large language models, and **`mastodon_auto_engage.py`** for external automation workflows.
*   **System Interaction:** **`browser_test.py`** handles web interaction capabilities.

## Setup Instructions

### Prerequisites

Ensure you have Python installed on your system.

### Installation

Clone the repository and install necessary dependencies:

```bash
git clone https://github.com/sherfries129/contextual-parser-engine.git
cd contextual-parser-engine
# Assuming dependencies are specified in requirements.txt or similar:
pip install -r requirements.txt  # (List dependencies will be defined by project requirements)
```

### Execution

The framework can be executed via dedicated scripts:

1.  **Setting up the Demo Environment:** Use the setup script to configure necessary prerequisites.
    ```bash
    python demo_setup.py
    ```
2.  **Generating and Processing Data:** Run the main generation pipeline.
    ```bash
    python generate.py
    ```
3.  **Building Context Manifests:** Use the catalog for system resource tracking.
    ```bash
    python build_catalog.py
    ```

### Testing

The system includes a robust suite of tests to ensure reliability:

*   **Run Regression Tests:**
    ```bash
    python tests/regression_methods.py
    ```
*   **Run Core Functionality Tests:**
    ```bash
    python tests/test_type_safety.py
    python tests/test_state_collision.py
    python tests/client.py
    python tests/system_tests.py
    python tests/minibus_tests.py
    ```