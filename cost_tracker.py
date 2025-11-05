#!/usr/bin/env python3
"""
Azure OpenAI Cost Tracker
=========================

Simple cost tracking tool for Azure OpenAI usage during learning.
Helps you monitor your $200 free credit usage and avoid surprises.

Usage: 
- Import and use in your lab scripts
- Run standalone to check current costs
- Set alerts to protect your free credit
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class AzureOpenAICostTracker:
    def __init__(self, log_file: str = "azure_openai_costs.json"):
        self.log_file = log_file
        self.pricing = {
            # Updated November 2024 pricing (per 1K tokens)
            "gpt-4o-mini": {"input": 0.00015, "output": 0.0006},
            "gpt-4o": {"input": 0.0025, "output": 0.01},
            "gpt-4-turbo": {"input": 0.01, "output": 0.03},
            "text-embedding-3-large": {"input": 0.00013, "output": 0},
            "text-embedding-3-small": {"input": 0.00002, "output": 0},
            "dall-e-3": {"per_image": 0.04},
            "dall-e-2": {"per_image": 0.02}
        }
        self.usage_log = self._load_log()
        self.free_credit_limit = 200.00  # Azure free account credit
    
    def _load_log(self) -> List[Dict]:
        """Load existing usage log."""
        if os.path.exists(self.log_file):
            try:
                with open(self.log_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def _save_log(self):
        """Save usage log to file."""
        with open(self.log_file, 'w') as f:
            json.dump(self.usage_log, f, indent=2, default=str)
    
    def log_chat_usage(self, model: str, prompt_tokens: int, completion_tokens: int, 
                      description: str = "Chat completion"):
        """Log chat/completion API usage."""
        model_key = self._normalize_model_name(model)
        
        if model_key not in self.pricing:
            print(f"⚠️ Warning: Unknown model '{model}', using gpt-4o-mini pricing")
            model_key = "gpt-4o-mini"
        
        input_cost = (prompt_tokens / 1000) * self.pricing[model_key]["input"]
        output_cost = (completion_tokens / 1000) * self.pricing[model_key]["output"]
        total_cost = input_cost + output_cost
        
        self._add_usage_entry({
            "type": "chat",
            "model": model,
            "description": description,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens,
            "input_cost": input_cost,
            "output_cost": output_cost,
            "total_cost": total_cost
        })
        
        return total_cost
    
    def log_embedding_usage(self, model: str, tokens: int, description: str = "Embeddings"):
        """Log embeddings API usage."""
        model_key = self._normalize_model_name(model)
        
        if model_key not in self.pricing:
            print(f"⚠️ Warning: Unknown model '{model}', using text-embedding-3-large pricing")
            model_key = "text-embedding-3-large"
        
        cost = (tokens / 1000) * self.pricing[model_key]["input"]
        
        self._add_usage_entry({
            "type": "embeddings",
            "model": model,
            "description": description,
            "tokens": tokens,
            "total_cost": cost
        })
        
        return cost
    
    def log_image_usage(self, model: str, num_images: int, description: str = "Image generation"):
        """Log image generation API usage."""
        model_key = self._normalize_model_name(model)
        
        if model_key not in self.pricing:
            print(f"⚠️ Warning: Unknown model '{model}', using dall-e-3 pricing")
            model_key = "dall-e-3"
        
        cost = num_images * self.pricing[model_key]["per_image"]
        
        self._add_usage_entry({
            "type": "images",
            "model": model,
            "description": description,
            "num_images": num_images,
            "total_cost": cost
        })
        
        return cost
    
    def _normalize_model_name(self, model: str) -> str:
        """Normalize model name to match pricing keys."""
        model = model.lower()
        if "gpt-4o-mini" in model or "chat-gpt4o-mini" in model:
            return "gpt-4o-mini"
        elif "gpt-4o" in model:
            return "gpt-4o"
        elif "gpt-4-turbo" in model:
            return "gpt-4-turbo"
        elif "text-embedding-3-large" in model:
            return "text-embedding-3-large"
        elif "text-embedding-3-small" in model:
            return "text-embedding-3-small"
        elif "dall-e-3" in model:
            return "dall-e-3"
        elif "dall-e-2" in model:
            return "dall-e-2"
        return model
    
    def _add_usage_entry(self, entry: Dict):
        """Add a usage entry to the log."""
        entry["timestamp"] = datetime.now().isoformat()
        self.usage_log.append(entry)
        self._save_log()
    
    def get_total_cost(self) -> float:
        """Get total cost across all usage."""
        return sum(entry.get("total_cost", 0) for entry in self.usage_log)
    
    def get_daily_cost(self, date: Optional[datetime] = None) -> float:
        """Get cost for a specific day."""
        if date is None:
            date = datetime.now()
        
        target_date = date.date()
        daily_entries = [
            entry for entry in self.usage_log
            if datetime.fromisoformat(entry["timestamp"]).date() == target_date
        ]
        
        return sum(entry.get("total_cost", 0) for entry in daily_entries)
    
    def get_remaining_credit(self) -> float:
        """Get remaining free credit."""
        return max(0, self.free_credit_limit - self.get_total_cost())
    
    def check_budget_status(self, alert_thresholds: List[float] = [50, 100, 150, 180]) -> Dict:
        """Check budget status and return alerts."""
        total_cost = self.get_total_cost()
        remaining = self.get_remaining_credit()
        
        status = {
            "total_spent": total_cost,
            "remaining_credit": remaining,
            "percentage_used": (total_cost / self.free_credit_limit) * 100,
            "alerts": []
        }
        
        for threshold in alert_thresholds:
            if total_cost >= threshold:
                status["alerts"].append(f"⚠️ Spent ${total_cost:.2f} (threshold: ${threshold})")
        
        if remaining < 20:
            status["alerts"].append(f"🚨 CRITICAL: Only ${remaining:.2f} credit remaining!")
        elif remaining < 50:
            status["alerts"].append(f"⚠️ WARNING: ${remaining:.2f} credit remaining")
        
        return status
    
    def generate_report(self) -> str:
        """Generate a detailed usage report."""
        total_cost = self.get_total_cost()
        today_cost = self.get_daily_cost()
        remaining = self.get_remaining_credit()
        
        # Group by type and model
        by_type = {}
        by_model = {}
        
        for entry in self.usage_log:
            entry_type = entry.get("type", "unknown")
            model = entry.get("model", "unknown")
            cost = entry.get("total_cost", 0)
            
            by_type[entry_type] = by_type.get(entry_type, 0) + cost
            by_model[model] = by_model.get(model, 0) + cost
        
        report = f"""
🏦 Azure OpenAI Cost Report
{'='*40}
📊 Total spent: ${total_cost:.4f}
💰 Remaining credit: ${remaining:.2f}
📈 Usage: {(total_cost/self.free_credit_limit)*100:.1f}% of free credit
📅 Today's cost: ${today_cost:.4f}

📋 Breakdown by Type:
{'-'*20}
"""
        for service_type, cost in sorted(by_type.items()):
            report += f"  {service_type}: ${cost:.4f}\n"
        
        report += f"""
📋 Breakdown by Model:
{'-'*20}
"""
        for model, cost in sorted(by_model.items()):
            report += f"  {model}: ${cost:.4f}\n"
        
        report += f"""
📅 Recent Activity (last 5 entries):
{'-'*35}
"""
        recent_entries = self.usage_log[-5:] if self.usage_log else []
        for entry in recent_entries:
            timestamp = datetime.fromisoformat(entry["timestamp"]).strftime("%m/%d %H:%M")
            description = entry.get("description", "Unknown")
            cost = entry.get("total_cost", 0)
            report += f"  {timestamp}: {description} - ${cost:.4f}\n"
        
        return report
    
    def export_csv(self, filename: str = "azure_openai_usage.csv"):
        """Export usage log to CSV."""
        import csv
        
        if not self.usage_log:
            print("No usage data to export.")
            return
        
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['timestamp', 'type', 'model', 'description', 'total_cost']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extraselector='ignore')
            
            writer.writeheader()
            for entry in self.usage_log:
                writer.writerow({k: entry.get(k, '') for k in fieldnames})
        
        print(f"✅ Usage data exported to {filename}")


def main():
    """Main function for standalone usage."""
    tracker = AzureOpenAICostTracker()
    
    if len(tracker.usage_log) == 0:
        print("📊 No usage data found. Start using Azure OpenAI to track costs!")
        print("\nTo track costs in your code, use:")
        print("```python")
        print("from cost_tracker import AzureOpenAICostTracker")
        print("tracker = AzureOpenAICostTracker()")
        print("tracker.log_chat_usage('gpt-4o-mini', prompt_tokens=100, completion_tokens=50)")
        print("```")
        return
    
    # Generate and display report
    report = tracker.generate_report()
    print(report)
    
    # Check budget status
    status = tracker.check_budget_status()
    
    if status["alerts"]:
        print("\n🚨 Budget Alerts:")
        for alert in status["alerts"]:
            print(f"  {alert}")
    else:
        print(f"\n✅ Budget Status: ${status['total_spent']:.2f} spent ({status['percentage_used']:.1f}% of free credit)")
    
    # Offer to export
    export = input("\n📤 Export usage data to CSV? (y/n): ").lower().strip()
    if export == 'y':
        tracker.export_csv()


if __name__ == "__main__":
    main()