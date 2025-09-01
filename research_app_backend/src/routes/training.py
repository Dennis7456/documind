"""
Training blueprint for model fine-tuning and optimization.
"""

import os
import json
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
from flask_login import login_required, current_user
from datetime import datetime

from ..utils.model_training import (
    prepare_training_data,
    fine_tune_classification_model,
    fine_tune_qa_model,
    quantize_model,
    evaluate_model,
    create_training_data_template,
    create_model_card,
    convert_to_onnx
)

# Create blueprint
training_bp = Blueprint('training', __name__, url_prefix='/api/training')

# Define allowed file extensions
ALLOWED_EXTENSIONS = {'json'}

# Define upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "training_data")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@training_bp.route('/upload', methods=['POST'])
@login_required
def upload_training_data():
    """Upload training data file."""
    # Check if user has permission to upload training data
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can upload training data'
        }), 403
    
    # Check if file is provided
    if 'file' not in request.files:
        return jsonify({
            'error': 'No file provided',
            'message': 'Please provide a training data file'
        }), 400
    
    file = request.files['file']
    
    # Check if file is empty
    if file.filename == '':
        return jsonify({
            'error': 'No file selected',
            'message': 'Please select a file to upload'
        }), 400
    
    # Check if file has allowed extension
    if not allowed_file(file.filename):
        return jsonify({
            'error': 'Invalid file type',
            'message': f'Only {", ".join(ALLOWED_EXTENSIONS)} files are allowed'
        }), 400
    
    # Save file
    filename = secure_filename(file.filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{filename}"
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)
    
    return jsonify({
        'message': 'Training data uploaded successfully',
        'file_path': file_path
    }), 200


@training_bp.route('/prepare', methods=['POST'])
@login_required
def prepare_data():
    """Prepare training data for fine-tuning."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can prepare training data'
        }), 403
    
    # Get request data
    data = request.json
    
    if not data or 'input_files' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide input_files'
        }), 400
    
    input_files = data['input_files']
    task_type = data.get('task_type', 'classification')
    test_size = data.get('test_size', 0.2)
    
    # Validate input files
    for file_path in input_files:
        if not os.path.exists(file_path):
            return jsonify({
                'error': 'File not found',
                'message': f'File {file_path} does not exist'
            }), 404
    
    try:
        # Prepare training data
        train_file, test_file = prepare_training_data(
            input_files=input_files,
            task_type=task_type,
            test_size=test_size
        )
        
        return jsonify({
            'message': 'Training data prepared successfully',
            'train_file': train_file,
            'test_file': test_file
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error preparing training data: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/fine-tune', methods=['POST'])
@login_required
def fine_tune():
    """Fine-tune a model."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can fine-tune models'
        }), 403
    
    # Get request data
    data = request.json
    
    if not data or 'train_file' not in data or 'test_file' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide train_file and test_file'
        }), 400
    
    train_file = data['train_file']
    test_file = data['test_file']
    task_type = data.get('task_type', 'classification')
    base_model = data.get('base_model', 'distilbert-base-uncased')
    num_labels = data.get('num_labels', 2)
    batch_size = data.get('batch_size', 16)
    learning_rate = data.get('learning_rate', 5e-5)
    num_epochs = data.get('num_epochs', 3)
    
    # Validate files
    if not os.path.exists(train_file):
        return jsonify({
            'error': 'File not found',
            'message': f'Train file {train_file} does not exist'
        }), 404
    
    if not os.path.exists(test_file):
        return jsonify({
            'error': 'File not found',
            'message': f'Test file {test_file} does not exist'
        }), 404
    
    try:
        # Fine-tune model
        if task_type == 'classification':
            model_path = fine_tune_classification_model(
                train_file=train_file,
                test_file=test_file,
                base_model=base_model,
                num_labels=num_labels,
                batch_size=batch_size,
                learning_rate=learning_rate,
                num_epochs=num_epochs
            )
        elif task_type == 'qa':
            model_path = fine_tune_qa_model(
                train_file=train_file,
                test_file=test_file,
                base_model=base_model,
                batch_size=batch_size,
                learning_rate=learning_rate,
                num_epochs=num_epochs
            )
        else:
            return jsonify({
                'error': 'Invalid task type',
                'message': f'Task type {task_type} is not supported'
            }), 400
        
        return jsonify({
            'message': 'Model fine-tuned successfully',
            'model_path': model_path
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error fine-tuning model: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/quantize', methods=['POST'])
@login_required
def quantize():
    """Quantize a model for faster inference."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can quantize models'
        }), 403
    
    # Get request data
    data = request.json
    
    if not data or 'model_path' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide model_path'
        }), 400
    
    model_path = data['model_path']
    quantization_type = data.get('quantization_type', 'dynamic')
    bits = data.get('bits', 8)
    
    # Validate model path
    if not os.path.exists(model_path):
        return jsonify({
            'error': 'Model not found',
            'message': f'Model {model_path} does not exist'
        }), 404
    
    try:
        # Quantize model
        output_path = quantize_model(
            model_path=model_path,
            quantization_type=quantization_type,
            bits=bits
        )
        
        return jsonify({
            'message': 'Model quantized successfully',
            'output_path': output_path
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error quantizing model: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/evaluate', methods=['POST'])
@login_required
def evaluate():
    """Evaluate a model on test data."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can evaluate models'
        }), 403
    
    # Get request data
    data = request.json
    
    if not data or 'model_path' not in data or 'test_file' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide model_path and test_file'
        }), 400
    
    model_path = data['model_path']
    test_file = data['test_file']
    
    # Validate paths
    if not os.path.exists(model_path):
        return jsonify({
            'error': 'Model not found',
            'message': f'Model {model_path} does not exist'
        }), 404
    
    if not os.path.exists(test_file):
        return jsonify({
            'error': 'File not found',
            'message': f'Test file {test_file} does not exist'
        }), 404
    
    try:
        # Evaluate model
        results = evaluate_model(
            model_path=model_path,
            test_file=test_file
        )
        
        return jsonify({
            'message': 'Model evaluated successfully',
            'results': results
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error evaluating model: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/template', methods=['POST'])
@login_required
def create_template():
    """Create a training data template."""
    # Get request data
    data = request.json
    
    if not data or 'output_file' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide output_file'
        }), 400
    
    output_file = data['output_file']
    task_type = data.get('task_type', 'classification')
    num_samples = data.get('num_samples', 10)
    
    try:
        # Create template
        template_path = create_training_data_template(
            output_file=output_file,
            task_type=task_type,
            num_samples=num_samples
        )
        
        return jsonify({
            'message': 'Template created successfully',
            'template_path': template_path
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error creating template: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/model-card', methods=['POST'])
@login_required
def create_card():
    """Create a model card for a fine-tuned model."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can create model cards'
        }), 403
    
    # Get request data
    data = request.json
    
    if not data or 'model_path' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide model_path'
        }), 400
    
    model_path = data['model_path']
    model_name = data.get('model_name', os.path.basename(model_path))
    model_description = data.get('model_description', 'Fine-tuned model for document processing')
    training_data_description = data.get('training_data_description', 'Custom training data')
    evaluation_results = data.get('evaluation_results', {})
    intended_use = data.get('intended_use', 'Document processing and question answering')
    limitations = data.get('limitations', 'May not perform well on out-of-domain data')
    
    # Validate model path
    if not os.path.exists(model_path):
        return jsonify({
            'error': 'Model not found',
            'message': f'Model {model_path} does not exist'
        }), 404
    
    try:
        # Create model card
        card_path = create_model_card(
            model_path=model_path,
            model_name=model_name,
            model_description=model_description,
            training_data_description=training_data_description,
            evaluation_results=evaluation_results,
            intended_use=intended_use,
            limitations=limitations
        )
        
        return jsonify({
            'message': 'Model card created successfully',
            'card_path': card_path
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error creating model card: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/convert-onnx', methods=['POST'])
@login_required
def convert_to_onnx_endpoint():
    """Convert a PyTorch model to ONNX format."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can convert models'
        }), 403
    
    # Get request data
    data = request.json
    
    if not data or 'model_path' not in data:
        return jsonify({
            'error': 'Invalid request',
            'message': 'Please provide model_path'
        }), 400
    
    model_path = data['model_path']
    batch_size = data.get('batch_size', 1)
    sequence_length = data.get('sequence_length', 512)
    
    # Validate model path
    if not os.path.exists(model_path):
        return jsonify({
            'error': 'Model not found',
            'message': f'Model {model_path} does not exist'
        }), 404
    
    try:
        # Convert model to ONNX
        onnx_path = convert_to_onnx(
            model_path=model_path,
            batch_size=batch_size,
            sequence_length=sequence_length
        )
        
        if not onnx_path:
            return jsonify({
                'error': 'Conversion failed',
                'message': 'ONNX conversion requires onnx and onnxruntime packages'
            }), 500
        
        return jsonify({
            'message': 'Model converted to ONNX successfully',
            'onnx_path': onnx_path
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"Error converting model to ONNX: {str(e)}")
        return jsonify({
            'error': 'Processing error',
            'message': str(e)
        }), 500


@training_bp.route('/models', methods=['GET'])
@login_required
def list_models():
    """List all available models."""
    # Define models directory
    models_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "models")
    
    # Check if directory exists
    if not os.path.exists(models_dir):
        return jsonify({
            'models': []
        }), 200
    
    # Get all subdirectories in models directory
    models = []
    for item in os.listdir(models_dir):
        item_path = os.path.join(models_dir, item)
        if os.path.isdir(item_path):
            # Get model metadata
            model_info = {
                'name': item,
                'path': item_path,
                'size_mb': round(sum(os.path.getsize(os.path.join(root, file)) 
                                    for root, _, files in os.walk(item_path) 
                                    for file in files) / (1024 * 1024), 2),
                'created': datetime.fromtimestamp(os.path.getctime(item_path)).isoformat(),
                'type': 'classification' if 'classification' in item else 'qa'
            }
            
            # Check if model has evaluation results
            eval_path = os.path.join(item_path, "eval_results.json")
            if os.path.exists(eval_path):
                with open(eval_path, 'r') as f:
                    model_info['evaluation'] = json.load(f)
            
            models.append(model_info)
    
    return jsonify({
        'models': models
    }), 200


@training_bp.route('/training-data', methods=['GET'])
@login_required
def list_training_data():
    """List all available training data files."""
    # Check if user has permission
    if not current_user.is_admin:
        return jsonify({
            'error': 'Permission denied',
            'message': 'Only administrators can view training data'
        }), 403
    
    # Define training data directory
    training_data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "training_data")
    
    # Check if directory exists
    if not os.path.exists(training_data_dir):
        return jsonify({
            'files': []
        }), 200
    
    # Get all files in training data directory
    files = []
    for item in os.listdir(training_data_dir):
        item_path = os.path.join(training_data_dir, item)
        if os.path.isfile(item_path) and item.endswith('.json'):
            # Get file metadata
            file_info = {
                'name': item,
                'path': item_path,
                'size_mb': round(os.path.getsize(item_path) / (1024 * 1024), 2),
                'created': datetime.fromtimestamp(os.path.getctime(item_path)).isoformat()
            }
            
            # Try to determine file type
            try:
                with open(item_path, 'r') as f:
                    data = json.load(f)
                    if isinstance(data, list) and len(data) > 0:
                        sample = data[0]
                        if 'question' in sample and 'context' in sample:
                            file_info['type'] = 'qa'
                        elif 'text' in sample and 'label' in sample:
                            file_info['type'] = 'classification'
                        elif 'text' in sample and 'entities' in sample:
                            file_info['type'] = 'entity_extraction'
                        else:
                            file_info['type'] = 'unknown'
                    else:
                        file_info['type'] = 'unknown'
            except:
                file_info['type'] = 'unknown'
            
            files.append(file_info)
    
    return jsonify({
        'files': files
    }), 200

