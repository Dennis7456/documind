"""
Model training and fine-tuning utilities for DocuMind.

This module provides functionality for preparing training data, fine-tuning models,
and optimizing models for production deployment.
"""

import os
import json
import logging
import numpy as np
from pathlib import Path
from typing import List, Dict, Any, Tuple, Optional, Union
from datetime import datetime

import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    AutoModelForQuestionAnswering,
    Trainer, 
    TrainingArguments,
    EarlyStoppingCallback,
    get_linear_schedule_with_warmup
)
from sklearn.model_selection import train_test_split
from datasets import Dataset as HFDataset

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Default paths
DEFAULT_TRAINING_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "training_data")
DEFAULT_MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "models")

# Ensure directories exist
os.makedirs(DEFAULT_TRAINING_DATA_DIR, exist_ok=True)
os.makedirs(DEFAULT_MODELS_DIR, exist_ok=True)


class DocumentDataset(Dataset):
    """Custom dataset for document-related tasks."""
    
    def __init__(self, texts: List[str], labels: List[Any], tokenizer, max_length: int = 512):
        """
        Initialize the dataset.
        
        Args:
            texts: List of text samples
            labels: List of corresponding labels
            tokenizer: Tokenizer to use for encoding texts
            max_length: Maximum sequence length
        """
        self.encodings = tokenizer(texts, truncation=True, padding=True, max_length=max_length)
        self.labels = labels
    
    def __getitem__(self, idx: int) -> Dict[str, torch.Tensor]:
        """Get a sample from the dataset."""
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item['labels'] = torch.tensor(self.labels[idx])
        return item
    
    def __len__(self) -> int:
        """Get the number of samples in the dataset."""
        return len(self.labels)


class QADataset(Dataset):
    """Dataset for question answering tasks."""
    
    def __init__(self, contexts: List[str], questions: List[str], answers: List[Dict[str, Any]], tokenizer, max_length: int = 512):
        """
        Initialize the QA dataset.
        
        Args:
            contexts: List of context passages
            questions: List of questions
            answers: List of answer dictionaries with 'text' and 'answer_start' keys
            tokenizer: Tokenizer to use for encoding
            max_length: Maximum sequence length
        """
        self.encodings = tokenizer(
            questions,
            contexts,
            truncation="only_second",
            padding=True,
            max_length=max_length,
            return_offsets_mapping=True
        )
        
        self.start_positions = []
        self.end_positions = []
        
        for i, (context, answer) in enumerate(zip(contexts, answers)):
            # Find the start and end token positions for the answer
            start_char = answer['answer_start']
            end_char = start_char + len(answer['text'])
            
            # Get the offset mapping for this example
            offsets = self.encodings.offset_mapping[i]
            
            # Find the start and end token positions
            start_position = 0
            end_position = 0
            
            for j, (start, end) in enumerate(offsets):
                if start <= start_char < end:
                    start_position = j
                if start <= end_char <= end:
                    end_position = j
                    break
            
            self.start_positions.append(start_position)
            self.end_positions.append(end_position)
        
        # Remove offset mapping as it's not needed for training
        self.encodings.pop("offset_mapping")
    
    def __getitem__(self, idx: int) -> Dict[str, torch.Tensor]:
        """Get a sample from the dataset."""
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item['start_positions'] = torch.tensor(self.start_positions[idx])
        item['end_positions'] = torch.tensor(self.end_positions[idx])
        return item
    
    def __len__(self) -> int:
        """Get the number of samples in the dataset."""
        return len(self.start_positions)


def prepare_training_data(
    input_files: List[str],
    output_dir: str = DEFAULT_TRAINING_DATA_DIR,
    task_type: str = "classification",
    test_size: float = 0.2,
    random_state: int = 42
) -> Tuple[str, str]:
    """
    Prepare training data from input files.
    
    Args:
        input_files: List of input file paths (JSON format)
        output_dir: Directory to save processed data
        task_type: Type of task ('classification', 'qa', 'entity_extraction')
        test_size: Proportion of data to use for testing
        random_state: Random seed for reproducibility
        
    Returns:
        Tuple of (train_file_path, test_file_path)
    """
    logger.info(f"Preparing training data for {task_type} task")
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Load and combine data from all input files
    combined_data = []
    for file_path in input_files:
        with open(file_path, 'r') as f:
            data = json.load(f)
            if isinstance(data, list):
                combined_data.extend(data)
            else:
                combined_data.append(data)
    
    # Split data into train and test sets
    train_data, test_data = train_test_split(
        combined_data, 
        test_size=test_size,
        random_state=random_state
    )
    
    # Generate output file paths
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    train_file = os.path.join(output_dir, f"{task_type}_train_{timestamp}.json")
    test_file = os.path.join(output_dir, f"{task_type}_test_{timestamp}.json")
    
    # Save train and test data
    with open(train_file, 'w') as f:
        json.dump(train_data, f, indent=2)
    
    with open(test_file, 'w') as f:
        json.dump(test_data, f, indent=2)
    
    logger.info(f"Training data saved to {train_file}")
    logger.info(f"Testing data saved to {test_file}")
    
    return train_file, test_file


def fine_tune_classification_model(
    train_file: str,
    test_file: str,
    base_model: str = "distilbert-base-uncased",
    num_labels: int = 2,
    output_dir: str = DEFAULT_MODELS_DIR,
    batch_size: int = 16,
    learning_rate: float = 5e-5,
    num_epochs: int = 3,
    max_length: int = 512,
    weight_decay: float = 0.01,
    warmup_steps: int = 500,
    save_steps: int = 1000,
    eval_steps: int = 500
) -> str:
    """
    Fine-tune a classification model.
    
    Args:
        train_file: Path to training data file (JSON)
        test_file: Path to test data file (JSON)
        base_model: Base model to fine-tune
        num_labels: Number of classification labels
        output_dir: Directory to save the fine-tuned model
        batch_size: Training batch size
        learning_rate: Learning rate
        num_epochs: Number of training epochs
        max_length: Maximum sequence length
        weight_decay: Weight decay for regularization
        warmup_steps: Number of warmup steps
        save_steps: Save model every N steps
        eval_steps: Evaluate model every N steps
        
    Returns:
        Path to the fine-tuned model
    """
    logger.info(f"Fine-tuning classification model based on {base_model}")
    
    # Load data
    with open(train_file, 'r') as f:
        train_data = json.load(f)
    
    with open(test_file, 'r') as f:
        test_data = json.load(f)
    
    # Extract texts and labels
    train_texts = [item['text'] for item in train_data]
    train_labels = [item['label'] for item in train_data]
    
    test_texts = [item['text'] for item in test_data]
    test_labels = [item['label'] for item in test_data]
    
    # Load tokenizer and model
    tokenizer = AutoTokenizer.from_pretrained(base_model)
    model = AutoModelForSequenceClassification.from_pretrained(
        base_model, 
        num_labels=num_labels
    )
    
    # Create datasets
    train_dataset = DocumentDataset(train_texts, train_labels, tokenizer, max_length)
    test_dataset = DocumentDataset(test_texts, test_labels, tokenizer, max_length)
    
    # Create model output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_output_dir = os.path.join(output_dir, f"classification_{timestamp}")
    os.makedirs(model_output_dir, exist_ok=True)
    
    # Define training arguments
    training_args = TrainingArguments(
        output_dir=model_output_dir,
        num_train_epochs=num_epochs,
        per_device_train_batch_size=batch_size,
        per_device_eval_batch_size=batch_size,
        warmup_steps=warmup_steps,
        weight_decay=weight_decay,
        logging_dir=os.path.join(model_output_dir, "logs"),
        logging_steps=100,
        save_steps=save_steps,
        eval_steps=eval_steps,
        evaluation_strategy="steps",
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        greater_is_better=True,
        save_total_limit=2,
    )
    
    # Create trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)]
    )
    
    # Train model
    trainer.train()
    
    # Evaluate model
    eval_result = trainer.evaluate()
    logger.info(f"Evaluation results: {eval_result}")
    
    # Save model and tokenizer
    trainer.save_model(model_output_dir)
    tokenizer.save_pretrained(model_output_dir)
    
    # Save evaluation results
    with open(os.path.join(model_output_dir, "eval_results.json"), "w") as f:
        json.dump(eval_result, f, indent=2)
    
    logger.info(f"Model saved to {model_output_dir}")
    
    return model_output_dir


def fine_tune_qa_model(
    train_file: str,
    test_file: str,
    base_model: str = "distilbert-base-uncased-distilled-squad",
    output_dir: str = DEFAULT_MODELS_DIR,
    batch_size: int = 16,
    learning_rate: float = 5e-5,
    num_epochs: int = 3,
    max_length: int = 512,
    weight_decay: float = 0.01,
    warmup_steps: int = 500,
    save_steps: int = 1000,
    eval_steps: int = 500
) -> str:
    """
    Fine-tune a question answering model.
    
    Args:
        train_file: Path to training data file (JSON)
        test_file: Path to test data file (JSON)
        base_model: Base model to fine-tune
        output_dir: Directory to save the fine-tuned model
        batch_size: Training batch size
        learning_rate: Learning rate
        num_epochs: Number of training epochs
        max_length: Maximum sequence length
        weight_decay: Weight decay for regularization
        warmup_steps: Number of warmup steps
        save_steps: Save model every N steps
        eval_steps: Evaluate model every N steps
        
    Returns:
        Path to the fine-tuned model
    """
    logger.info(f"Fine-tuning QA model based on {base_model}")
    
    # Load data
    with open(train_file, 'r') as f:
        train_data = json.load(f)
    
    with open(test_file, 'r') as f:
        test_data = json.load(f)
    
    # Extract contexts, questions, and answers
    train_contexts = [item['context'] for item in train_data]
    train_questions = [item['question'] for item in train_data]
    train_answers = [item['answer'] for item in train_data]
    
    test_contexts = [item['context'] for item in test_data]
    test_questions = [item['question'] for item in test_data]
    test_answers = [item['answer'] for item in test_data]
    
    # Load tokenizer and model
    tokenizer = AutoTokenizer.from_pretrained(base_model)
    model = AutoModelForQuestionAnswering.from_pretrained(base_model)
    
    # Create datasets
    train_dataset = QADataset(train_contexts, train_questions, train_answers, tokenizer, max_length)
    test_dataset = QADataset(test_contexts, test_questions, test_answers, tokenizer, max_length)
    
    # Create model output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_output_dir = os.path.join(output_dir, f"qa_{timestamp}")
    os.makedirs(model_output_dir, exist_ok=True)
    
    # Define training arguments
    training_args = TrainingArguments(
        output_dir=model_output_dir,
        num_train_epochs=num_epochs,
        per_device_train_batch_size=batch_size,
        per_device_eval_batch_size=batch_size,
        warmup_steps=warmup_steps,
        weight_decay=weight_decay,
        logging_dir=os.path.join(model_output_dir, "logs"),
        logging_steps=100,
        save_steps=save_steps,
        eval_steps=eval_steps,
        evaluation_strategy="steps",
        load_best_model_at_end=True,
        save_total_limit=2,
    )
    
    # Create trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)]
    )
    
    # Train model
    trainer.train()
    
    # Evaluate model
    eval_result = trainer.evaluate()
    logger.info(f"Evaluation results: {eval_result}")
    
    # Save model and tokenizer
    trainer.save_model(model_output_dir)
    tokenizer.save_pretrained(model_output_dir)
    
    # Save evaluation results
    with open(os.path.join(model_output_dir, "eval_results.json"), "w") as f:
        json.dump(eval_result, f, indent=2)
    
    logger.info(f"Model saved to {model_output_dir}")
    
    return model_output_dir


def quantize_model(
    model_path: str,
    output_dir: Optional[str] = None,
    quantization_type: str = "dynamic",
    bits: int = 8
) -> str:
    """
    Quantize a model for faster inference and smaller size.
    
    Args:
        model_path: Path to the model to quantize
        output_dir: Directory to save the quantized model (defaults to model_path + "_quantized")
        quantization_type: Type of quantization ('dynamic', 'static', or 'aware')
        bits: Number of bits for quantization (8 or 16)
        
    Returns:
        Path to the quantized model
    """
    logger.info(f"Quantizing model at {model_path}")
    
    # Set output directory
    if output_dir is None:
        output_dir = f"{model_path}_quantized_{bits}bit"
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Load model and tokenizer
    model_type = "classification" if "classification" in model_path else "qa"
    
    if model_type == "classification":
        model = AutoModelForSequenceClassification.from_pretrained(model_path)
    else:
        model = AutoModelForQuestionAnswering.from_pretrained(model_path)
    
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    
    # Perform quantization
    if quantization_type == "dynamic":
        # Dynamic quantization
        quantized_model = torch.quantization.quantize_dynamic(
            model, {torch.nn.Linear}, dtype=torch.qint8 if bits == 8 else torch.float16
        )
    elif quantization_type == "static":
        # Static quantization (requires calibration data)
        logger.warning("Static quantization requires calibration data. Using dynamic quantization instead.")
        quantized_model = torch.quantization.quantize_dynamic(
            model, {torch.nn.Linear}, dtype=torch.qint8 if bits == 8 else torch.float16
        )
    elif quantization_type == "aware":
        # Quantization-aware training (requires retraining)
        logger.warning("Quantization-aware training requires retraining. Using dynamic quantization instead.")
        quantized_model = torch.quantization.quantize_dynamic(
            model, {torch.nn.Linear}, dtype=torch.qint8 if bits == 8 else torch.float16
        )
    else:
        raise ValueError(f"Unknown quantization type: {quantization_type}")
    
    # Save quantized model
    torch.save(quantized_model.state_dict(), os.path.join(output_dir, "pytorch_model.bin"))
    
    # Copy model configuration and tokenizer files
    model.config.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    
    # Save quantization metadata
    quantization_info = {
        "original_model_path": model_path,
        "quantization_type": quantization_type,
        "bits": bits,
        "date": datetime.now().isoformat()
    }
    
    with open(os.path.join(output_dir, "quantization_info.json"), "w") as f:
        json.dump(quantization_info, f, indent=2)
    
    logger.info(f"Quantized model saved to {output_dir}")
    
    return output_dir


def create_training_data_template(
    output_file: str,
    task_type: str = "classification",
    num_samples: int = 10
) -> str:
    """
    Create a template for training data.
    
    Args:
        output_file: Path to save the template
        task_type: Type of task ('classification', 'qa', 'entity_extraction')
        num_samples: Number of sample entries to create
        
    Returns:
        Path to the created template file
    """
    logger.info(f"Creating {task_type} training data template with {num_samples} samples")
    
    if task_type == "classification":
        template = [
            {
                "text": f"Sample document text {i}. Replace this with actual document content.",
                "label": i % 2  # Binary classification example (0 or 1)
            }
            for i in range(num_samples)
        ]
    elif task_type == "qa":
        template = [
            {
                "context": f"Sample context {i}. This is a paragraph of text that contains the answer to the question.",
                "question": f"Sample question {i}?",
                "answer": {
                    "text": "Sample answer",
                    "answer_start": 15  # Character position where the answer starts in the context
                }
            }
            for i in range(num_samples)
        ]
    elif task_type == "entity_extraction":
        template = [
            {
                "text": f"Sample document text {i} mentioning John Doe and Microsoft.",
                "entities": [
                    {"text": "John Doe", "start": 28, "end": 36, "label": "PERSON"},
                    {"text": "Microsoft", "start": 41, "end": 50, "label": "ORG"}
                ]
            }
            for i in range(num_samples)
        ]
    else:
        raise ValueError(f"Unknown task type: {task_type}")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(os.path.abspath(output_file)), exist_ok=True)
    
    # Save template
    with open(output_file, 'w') as f:
        json.dump(template, f, indent=2)
    
    logger.info(f"Template saved to {output_file}")
    
    return output_file


def evaluate_model(
    model_path: str,
    test_file: str,
    output_file: Optional[str] = None,
    batch_size: int = 16
) -> Dict[str, Any]:
    """
    Evaluate a fine-tuned model on test data.
    
    Args:
        model_path: Path to the model
        test_file: Path to test data file (JSON)
        output_file: Path to save evaluation results (optional)
        batch_size: Batch size for evaluation
        
    Returns:
        Dictionary of evaluation metrics
    """
    logger.info(f"Evaluating model at {model_path}")
    
    # Determine model type
    model_type = "classification" if "classification" in model_path else "qa"
    
    # Load test data
    with open(test_file, 'r') as f:
        test_data = json.load(f)
    
    # Load model and tokenizer
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    
    if model_type == "classification":
        model = AutoModelForSequenceClassification.from_pretrained(model_path)
        
        # Extract texts and labels
        test_texts = [item['text'] for item in test_data]
        test_labels = [item['label'] for item in test_data]
        
        # Create dataset
        test_dataset = DocumentDataset(test_texts, test_labels, tokenizer)
    else:  # QA model
        model = AutoModelForQuestionAnswering.from_pretrained(model_path)
        
        # Extract contexts, questions, and answers
        test_contexts = [item['context'] for item in test_data]
        test_questions = [item['question'] for item in test_data]
        test_answers = [item['answer'] for item in test_data]
        
        # Create dataset
        test_dataset = QADataset(test_contexts, test_questions, test_answers, tokenizer)
    
    # Create data loader
    test_loader = DataLoader(test_dataset, batch_size=batch_size)
    
    # Set up trainer for evaluation
    training_args = TrainingArguments(
        output_dir=os.path.join(model_path, "eval"),
        per_device_eval_batch_size=batch_size,
        report_to="none"
    )
    
    trainer = Trainer(
        model=model,
        args=training_args,
        eval_dataset=test_dataset
    )
    
    # Evaluate model
    eval_results = trainer.evaluate()
    
    # Save evaluation results if output file is specified
    if output_file:
        os.makedirs(os.path.dirname(os.path.abspath(output_file)), exist_ok=True)
        with open(output_file, 'w') as f:
            json.dump(eval_results, f, indent=2)
        logger.info(f"Evaluation results saved to {output_file}")
    
    return eval_results


def create_model_card(
    model_path: str,
    model_name: str,
    model_description: str,
    training_data_description: str,
    evaluation_results: Dict[str, Any],
    intended_use: str,
    limitations: str,
    output_file: Optional[str] = None
) -> str:
    """
    Create a model card for a fine-tuned model.
    
    Args:
        model_path: Path to the model
        model_name: Name of the model
        model_description: Description of the model
        training_data_description: Description of the training data
        evaluation_results: Dictionary of evaluation metrics
        intended_use: Description of intended use cases
        limitations: Description of limitations
        output_file: Path to save the model card (defaults to model_path/MODEL_CARD.md)
        
    Returns:
        Path to the created model card
    """
    logger.info(f"Creating model card for {model_name}")
    
    # Set output file path
    if output_file is None:
        output_file = os.path.join(model_path, "MODEL_CARD.md")
    
    # Create model card content
    model_card = f"""# Model Card: {model_name}

## Model Description

{model_description}

## Training Data

{training_data_description}

## Evaluation Results

```
{json.dumps(evaluation_results, indent=2)}
```

## Intended Use

{intended_use}

## Limitations

{limitations}

## Technical Specifications

- **Model Type:** {"Classification" if "classification" in model_path else "Question Answering"}
- **Base Model:** {os.path.basename(model_path).split('_')[0]}
- **Training Date:** {datetime.now().strftime("%Y-%m-%d")}
- **Model Size:** {get_model_size(model_path)} MB
- **Framework:** PyTorch + Transformers
- **License:** Apache 2.0
"""
    
    # Save model card
    with open(output_file, 'w') as f:
        f.write(model_card)
    
    logger.info(f"Model card saved to {output_file}")
    
    return output_file


def get_model_size(model_path: str) -> float:
    """
    Get the size of a model in megabytes.
    
    Args:
        model_path: Path to the model
        
    Returns:
        Size of the model in MB
    """
    model_size_bytes = 0
    
    for root, _, files in os.walk(model_path):
        for file in files:
            file_path = os.path.join(root, file)
            model_size_bytes += os.path.getsize(file_path)
    
    return round(model_size_bytes / (1024 * 1024), 2)  # Convert to MB


def convert_to_onnx(
    model_path: str,
    output_dir: Optional[str] = None,
    batch_size: int = 1,
    sequence_length: int = 512
) -> str:
    """
    Convert a PyTorch model to ONNX format for faster inference.
    
    Args:
        model_path: Path to the PyTorch model
        output_dir: Directory to save the ONNX model (defaults to model_path + "_onnx")
        batch_size: Batch size for the ONNX model
        sequence_length: Maximum sequence length
        
    Returns:
        Path to the ONNX model
    """
    try:
        import onnx
        import onnxruntime
    except ImportError:
        logger.error("ONNX conversion requires onnx and onnxruntime packages. Please install them first.")
        return ""
    
    logger.info(f"Converting model at {model_path} to ONNX format")
    
    # Set output directory
    if output_dir is None:
        output_dir = f"{model_path}_onnx"
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Determine model type
    model_type = "classification" if "classification" in model_path else "qa"
    
    # Load model and tokenizer
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    
    if model_type == "classification":
        model = AutoModelForSequenceClassification.from_pretrained(model_path)
    else:
        model = AutoModelForQuestionAnswering.from_pretrained(model_path)
    
    # Create dummy input
    dummy_input_ids = torch.ones((batch_size, sequence_length), dtype=torch.long)
    dummy_attention_mask = torch.ones((batch_size, sequence_length), dtype=torch.long)
    dummy_token_type_ids = torch.zeros((batch_size, sequence_length), dtype=torch.long)
    
    # Set model to evaluation mode
    model.eval()
    
    # Export to ONNX
    onnx_path = os.path.join(output_dir, "model.onnx")
    
    torch.onnx.export(
        model,
        (dummy_input_ids, dummy_attention_mask, dummy_token_type_ids),
        onnx_path,
        export_params=True,
        opset_version=11,
        input_names=["input_ids", "attention_mask", "token_type_ids"],
        output_names=["output"],
        dynamic_axes={
            "input_ids": {0: "batch_size", 1: "sequence_length"},
            "attention_mask": {0: "batch_size", 1: "sequence_length"},
            "token_type_ids": {0: "batch_size", 1: "sequence_length"},
            "output": {0: "batch_size"}
        }
    )
    
    # Verify the ONNX model
    onnx_model = onnx.load(onnx_path)
    onnx.checker.check_model(onnx_model)
    
    # Save tokenizer and configuration
    tokenizer.save_pretrained(output_dir)
    model.config.save_pretrained(output_dir)
    
    # Save conversion metadata
    conversion_info = {
        "original_model_path": model_path,
        "model_type": model_type,
        "batch_size": batch_size,
        "sequence_length": sequence_length,
        "date": datetime.now().isoformat()
    }
    
    with open(os.path.join(output_dir, "conversion_info.json"), "w") as f:
        json.dump(conversion_info, f, indent=2)
    
    logger.info(f"ONNX model saved to {output_dir}")
    
    return output_dir


if __name__ == "__main__":
    # Example usage
    print("Model training utilities loaded. Use these functions to fine-tune and optimize models.")
    print(f"Default training data directory: {DEFAULT_TRAINING_DATA_DIR}")
    print(f"Default models directory: {DEFAULT_MODELS_DIR}")

