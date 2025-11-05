"""
Mansa Deep Learning Model
A comprehensive deep learning framework built with PyTorch
"""

import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
from torch.utils.data import DataLoader, Dataset
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import os
from typing import Tuple, List, Optional, Dict, Any
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MansaDataset(Dataset):
    """Custom dataset class for Mansa deep learning model"""
    
    def __init__(self, features: np.ndarray, targets: np.ndarray = None):
        """
        Initialize dataset
        
        Args:
            features: Input features (n_samples, n_features)
            targets: Target labels (n_samples,) - optional for unsupervised learning
        """
        self.features = torch.FloatTensor(features)
        self.targets = torch.LongTensor(targets) if targets is not None else None
        
    def __len__(self):
        return len(self.features)
    
    def __getitem__(self, idx):
        if self.targets is not None:
            return self.features[idx], self.targets[idx]
        return self.features[idx]

class MansaDeepModel(nn.Module):
    """
    Main deep learning model class for Mansa
    Supports both classification and regression tasks
    """
    
    def __init__(self, 
                 input_size: int,
                 hidden_sizes: List[int] = [128, 64, 32],
                 output_size: int = 1,
                 dropout_rate: float = 0.2,
                 activation: str = 'relu',
                 task_type: str = 'classification'):
        """
        Initialize the deep learning model
        
        Args:
            input_size: Number of input features
            hidden_sizes: List of hidden layer sizes
            output_size: Number of output neurons
            dropout_rate: Dropout probability
            activation: Activation function ('relu', 'tanh', 'sigmoid')
            task_type: Type of task ('classification' or 'regression')
        """
        super(MansaDeepModel, self).__init__()
        
        self.input_size = input_size
        self.hidden_sizes = hidden_sizes
        self.output_size = output_size
        self.dropout_rate = dropout_rate
        self.task_type = task_type
        
        # Define activation function
        if activation == 'relu':
            self.activation = nn.ReLU()
        elif activation == 'tanh':
            self.activation = nn.Tanh()
        elif activation == 'sigmoid':
            self.activation = nn.Sigmoid()
        else:
            self.activation = nn.ReLU()
        
        # Build the network layers
        layers = []
        prev_size = input_size
        
        for hidden_size in hidden_sizes:
            layers.extend([
                nn.Linear(prev_size, hidden_size),
                self.activation,
                nn.Dropout(dropout_rate),
                nn.BatchNorm1d(hidden_size)
            ])
            prev_size = hidden_size
        
        # Output layer
        layers.append(nn.Linear(prev_size, output_size))
        
        # For classification, add softmax (handled in forward pass)
        if task_type == 'classification' and output_size > 1:
            layers.append(nn.Softmax(dim=1))
        
        self.network = nn.Sequential(*layers)
        
        # Initialize weights
        self._initialize_weights()
    
    def _initialize_weights(self):
        """Initialize network weights using Xavier initialization"""
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.constant_(module.bias, 0)
    
    def forward(self, x):
        """Forward pass through the network"""
        return self.network(x)
    
    def predict(self, x):
        """Make predictions on input data"""
        self.eval()
        with torch.no_grad():
            predictions = self.forward(x)
            if self.task_type == 'classification':
                return torch.argmax(predictions, dim=1)
            return predictions

class MansaTrainer:
    """Training class for Mansa deep learning model"""
    
    def __init__(self, 
                 model: MansaDeepModel,
                 learning_rate: float = 0.001,
                 weight_decay: float = 1e-5,
                 device: str = 'auto'):
        """
        Initialize trainer
        
        Args:
            model: MansaDeepModel instance
            learning_rate: Learning rate for optimizer
            weight_decay: Weight decay for regularization
            device: Device to use ('cpu', 'cuda', or 'auto')
        """
        self.model = model
        
        # Set device
        if device == 'auto':
            self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        else:
            self.device = torch.device(device)
        
        self.model.to(self.device)
        
        # Set up optimizer and loss function
        self.optimizer = optim.Adam(model.parameters(), 
                                  lr=learning_rate, 
                                  weight_decay=weight_decay)
        
        if model.task_type == 'classification':
            self.criterion = nn.CrossEntropyLoss()
        else:
            self.criterion = nn.MSELoss()
        
        # Training history
        self.train_losses = []
        self.val_losses = []
        self.train_accuracies = []
        self.val_accuracies = []
    
    def train_epoch(self, train_loader: DataLoader) -> Tuple[float, float]:
        """Train for one epoch"""
        self.model.train()
        total_loss = 0
        correct = 0
        total = 0
        
        for batch_idx, (data, target) in enumerate(train_loader):
            data, target = data.to(self.device), target.to(self.device)
            
            self.optimizer.zero_grad()
            output = self.model(data)
            
            if self.model.task_type == 'classification':
                loss = self.criterion(output, target)
                pred = output.argmax(dim=1, keepdim=True)
                correct += pred.eq(target.view_as(pred)).sum().item()
            else:
                loss = self.criterion(output.squeeze(), target.float())
                pred = output.squeeze()
            
            loss.backward()
            self.optimizer.step()
            
            total_loss += loss.item()
            total += target.size(0)
        
        avg_loss = total_loss / len(train_loader)
        accuracy = 100. * correct / total if self.model.task_type == 'classification' else 0
        
        return avg_loss, accuracy
    
    def validate(self, val_loader: DataLoader) -> Tuple[float, float]:
        """Validate the model"""
        self.model.eval()
        total_loss = 0
        correct = 0
        total = 0
        
        with torch.no_grad():
            for data, target in val_loader:
                data, target = data.to(self.device), target.to(self.device)
                output = self.model(data)
                
                if self.model.task_type == 'classification':
                    loss = self.criterion(output, target)
                    pred = output.argmax(dim=1, keepdim=True)
                    correct += pred.eq(target.view_as(pred)).sum().item()
                else:
                    loss = self.criterion(output.squeeze(), target.float())
                
                total_loss += loss.item()
                total += target.size(0)
        
        avg_loss = total_loss / len(val_loader)
        accuracy = 100. * correct / total if self.model.task_type == 'classification' else 0
        
        return avg_loss, accuracy
    
    def train(self, 
              train_loader: DataLoader,
              val_loader: DataLoader,
              epochs: int = 100,
              early_stopping_patience: int = 10,
              save_best: bool = True,
              model_save_path: str = 'best_model.pth') -> Dict[str, List[float]]:
        """
        Train the model
        
        Args:
            train_loader: Training data loader
            val_loader: Validation data loader
            epochs: Number of training epochs
            early_stopping_patience: Patience for early stopping
            save_best: Whether to save the best model
            model_save_path: Path to save the best model
            
        Returns:
            Dictionary containing training history
        """
        best_val_loss = float('inf')
        patience_counter = 0
        
        logger.info(f"Training on device: {self.device}")
        logger.info(f"Model parameters: {sum(p.numel() for p in self.model.parameters())}")
        
        for epoch in range(epochs):
            # Train
            train_loss, train_acc = self.train_epoch(train_loader)
            
            # Validate
            val_loss, val_acc = self.validate(val_loader)
            
            # Store history
            self.train_losses.append(train_loss)
            self.val_losses.append(val_loss)
            self.train_accuracies.append(train_acc)
            self.val_accuracies.append(val_acc)
            
            # Log progress
            if epoch % 10 == 0 or epoch == epochs - 1:
                logger.info(f'Epoch {epoch:3d}: Train Loss: {train_loss:.4f}, '
                          f'Train Acc: {train_acc:.2f}%, Val Loss: {val_loss:.4f}, '
                          f'Val Acc: {val_acc:.2f}%')
            
            # Early stopping and model saving
            if val_loss < best_val_loss:
                best_val_loss = val_loss
                patience_counter = 0
                if save_best:
                    torch.save(self.model.state_dict(), model_save_path)
            else:
                patience_counter += 1
                if patience_counter >= early_stopping_patience:
                    logger.info(f"Early stopping at epoch {epoch}")
                    break
        
        return {
            'train_losses': self.train_losses,
            'val_losses': self.val_losses,
            'train_accuracies': self.train_accuracies,
            'val_accuracies': self.val_accuracies
        }
    
    def plot_training_history(self, save_path: str = None):
        """Plot training history"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
        
        # Plot losses
        ax1.plot(self.train_losses, label='Train Loss')
        ax1.plot(self.val_losses, label='Validation Loss')
        ax1.set_title('Training and Validation Loss')
        ax1.set_xlabel('Epoch')
        ax1.set_ylabel('Loss')
        ax1.legend()
        ax1.grid(True)
        
        # Plot accuracies (for classification)
        if self.model.task_type == 'classification':
            ax2.plot(self.train_accuracies, label='Train Accuracy')
            ax2.plot(self.val_accuracies, label='Validation Accuracy')
            ax2.set_title('Training and Validation Accuracy')
            ax2.set_xlabel('Epoch')
            ax2.set_ylabel('Accuracy (%)')
            ax2.legend()
            ax2.grid(True)
        else:
            ax2.text(0.5, 0.5, 'Accuracy plot not available\nfor regression tasks', 
                    ha='center', va='center', transform=ax2.transAxes)
            ax2.set_title('Training History')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()

def create_sample_data(n_samples: int = 1000, 
                      n_features: int = 20, 
                      n_classes: int = 3,
                      task_type: str = 'classification') -> Tuple[np.ndarray, np.ndarray]:
    """
    Create sample data for demonstration
    
    Args:
        n_samples: Number of samples
        n_features: Number of features
        n_classes: Number of classes (for classification)
        task_type: Type of task
        
    Returns:
        Tuple of (features, targets)
    """
    np.random.seed(42)
    
    # Generate features
    features = np.random.randn(n_samples, n_features)
    
    if task_type == 'classification':
        # Create linearly separable classes
        weights = np.random.randn(n_features, n_classes)
        logits = features @ weights
        targets = np.argmax(logits, axis=1)
    else:
        # Create regression targets
        weights = np.random.randn(n_features)
        targets = features @ weights + 0.1 * np.random.randn(n_samples)
    
    return features, targets

def main():
    """Main function demonstrating the Mansa deep learning model"""
    
    # Configuration
    config = {
        'input_size': 20,
        'hidden_sizes': [128, 64, 32],
        'output_size': 3,
        'dropout_rate': 0.2,
        'learning_rate': 0.001,
        'batch_size': 32,
        'epochs': 50,
        'task_type': 'classification'
    }
    
    logger.info("Creating sample data...")
    features, targets = create_sample_data(
        n_samples=1000,
        n_features=config['input_size'],
        n_classes=config['output_size'],
        task_type=config['task_type']
    )
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        features, targets, test_size=0.2, random_state=42, stratify=targets
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X_train, y_train, test_size=0.2, random_state=42, stratify=y_train
    )
    
    # Normalize features
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_val = scaler.transform(X_val)
    X_test = scaler.transform(X_test)
    
    # Create datasets
    train_dataset = MansaDataset(X_train, y_train)
    val_dataset = MansaDataset(X_val, y_val)
    test_dataset = MansaDataset(X_test, y_test)
    
    # Create data loaders
    train_loader = DataLoader(train_dataset, batch_size=config['batch_size'], shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=config['batch_size'], shuffle=False)
    test_loader = DataLoader(test_dataset, batch_size=config['batch_size'], shuffle=False)
    
    # Create model
    logger.info("Creating model...")
    model = MansaDeepModel(
        input_size=config['input_size'],
        hidden_sizes=config['hidden_sizes'],
        output_size=config['output_size'],
        dropout_rate=config['dropout_rate'],
        task_type=config['task_type']
    )
    
    # Create trainer
    trainer = MansaTrainer(
        model=model,
        learning_rate=config['learning_rate']
    )
    
    # Train model
    logger.info("Starting training...")
    history = trainer.train(
        train_loader=train_loader,
        val_loader=val_loader,
        epochs=config['epochs'],
        early_stopping_patience=10
    )
    
    # Plot training history
    trainer.plot_training_history()
    
    # Evaluate on test set
    logger.info("Evaluating on test set...")
    test_loss, test_acc = trainer.validate(test_loader)
    logger.info(f"Test Loss: {test_loss:.4f}, Test Accuracy: {test_acc:.2f}%")
    
    # Make predictions on test set
    model.eval()
    with torch.no_grad():
        test_predictions = []
        for data, _ in test_loader:
            data = data.to(trainer.device)
            pred = model.predict(data)
            test_predictions.extend(pred.cpu().numpy())
    
    logger.info(f"Sample predictions: {test_predictions[:10]}")
    logger.info("Training completed successfully!")

if __name__ == "__main__":
    main()
