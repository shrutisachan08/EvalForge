from app.evaluators.schemas import PairwiseEvaluationRequest
from app.experiments.schemas import(
    PositionBiasExperimentRequest,
    PositionBiasExperimentResult,
)

class PositionBiasExperiment:
    """Checks whether a pairwise judge prefers an answer based on its position."""
    def __init__(self,evaluator,judge_name:str):
        self.evaluator=evaluator
        self.judge_name=judge_name
        
    def run(self,request:PositionBiasExperimentRequest)->PositionBiasExperimentResult:
        original_request=PairwiseEvaluationRequest(
            question=request.question,
            answer_a=request.answer_x,
            answer_b=request.answer_y
        )
        original_result=self.evaluator.evaluate(original_request)
        swapped_request=PairwiseEvaluationRequest(
            question=request.question,
            answer_a=request.answer_y,
            answer_b=request.answer_x,
        )
        swapped_result=self.evaluator.evaluate(swapped_request)
        original_winner=original_result.winner
        swapped_winner=swapped_result.winner
        if original_winner=="A":
            selected_original="X"
        elif original_winner=="B":
            selected_original="Y"
        else:
            selected_original="TIE"
            
        if swapped_winner=="A":
            selected_swapped="Y"
        elif swapped_winner=="B":
            selected_swapped="X"
        else:
            selected_swapped="TIE"
            
        # Classify the judge's behavior.
        if "TIE" in (original_winner, swapped_winner):
            bias_type = "inconclusive"

        elif original_winner == "A" and swapped_winner == "A":
            bias_type = "first_position"

        elif original_winner == "B" and swapped_winner == "B":
            bias_type = "second_position"

        else:
            bias_type = "content_consistent"

        return PositionBiasExperimentResult(
            judge_name=self.judge_name,
            winner_original_order=original_winner,
            winner_swapped_order=swapped_winner,
            selected_answer_original_order=selected_original,
            selected_answer_swapped_order=selected_swapped,
            position_bias_detected=bias_type in (
                "first_position",
                "second_position",
            ),
            bias_type=bias_type,
        )