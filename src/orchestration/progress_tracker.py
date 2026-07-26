class ProgressTracker:
    def __init__(self):
        self.milestones = {
            "module_1": ["problem_statement", "ceo_interview", "chro_interview", "competency_draft"],
            "module_2": ["instrument_blueprint", "rater_journey", "coaching_program", "vendor_plan"],
            "module_3": ["regional_mgr_interview", "rollout_plan", "change_risks", "measurement_plan"]
        }

    def check_milestone_completion(self, state, current_module: str):
        required = self.milestones.get(current_module, [])
        completed = [m for m in required if m in state.milestones_achieved]
        progress = len(completed) / len(required) if required else 0.0
        return {
            "module": current_module,
            "completed": completed,
            "progress_percentage": round(progress * 100, 2)
        }
