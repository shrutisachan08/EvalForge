from typing import Any
import statistics
class scoreAggregator:
    def aggregate(self,judge_results:list[dict[str,Any]])->dict[str,Any]:
        successful_results=[
            record["result"]
            for record in judge_results
            if record["status"] == "success"
            and record["result"] is not None
        ]
        if not successful_results:
            raise ValueError("No successful judge results are availaible.")
        criteria=[
            "correctness",
            "relevance",
            "completeness",
            "clarity",
            "overall_score",
        ]
        aggregated_score={}
        for criterion in criteria:
            scores=[]
            for result in successful_results:
                if criterion=="overall_score":
                    score=result.get("overall_score")
                else:
                    criterion_result=result.get(criterion)
                    score=(
                        criterion_result.get("score")
                        if isinstance(criterion_result,dict)
                        else None
                    )
                if isinstance(score,(int,float)) and not isinstance(score,bool):
                    scores.append(float(score))
            if not scores:
                continue
            aggregated_score[criterion] = {
                "mean": statistics.mean(scores),
                "median": statistics.median(scores),
                "standard_deviation": statistics.pstdev(scores),
                "minimum": min(scores),
                "maximum": max(scores),
                "range": max(scores) - min(scores),
                "judge_count": len(scores),
            }

        return {
            "successful_judge_count": len(successful_results),
            "aggregated_scores": aggregated_score,
        }
