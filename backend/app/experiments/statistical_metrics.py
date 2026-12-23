import math
from scipy.stats import pearsonr, spearmanr
class StatisticalMetrics:
    CRITERIA=[
        "correctness",
        "relevance",
        "completeness",
        "clarity",
        "overall_score"
    ]
    def calculate(self,comparison_reports:list[dict])->dict:
        if not comparison_reports:
            raise ValueError("At least one comparison report is required.")
        results={}
        for criterion in self.CRITERIA:
            llm_scores=[]
            human_scores=[]
            for report in comparison_reports:
                criterion_data=report["comparison"][criterion]
                llm_scores.append(float(criterion_data["llm_score"]))
                human_scores.append(float(criterion_data["human_average_score"]))
            count=len(llm_scores)
            absolute_errors=[
                abs(llm-human)
                for llm,human in zip(llm_scores,human_scores)
            ]
            mae=sum(absolute_errors)/count
            squared_errors=[
                (llm-human)**2
                for llm,human in zip(llm_scores,human_scores)
            ]
            rmse=math.sqrt(sum(squared_errors)/count)
            pearson=None
            spearman=None
            if(count>=2
               and len(set(llm_scores))>1 and len(set(human_scores))>1):
                pearson=float(
                    pearsonr(llm_scores,human_scores).statistic
                )
                spearman=float(
                    spearmanr(llm_scores,human_scores).statistic
                )
            results[criterion] = {
                "sample_count": count,
                "pearson_correlation": pearson,
                "spearman_correlation": spearman,
                "mae": mae,
                "rmse": rmse,
            }

        return results
