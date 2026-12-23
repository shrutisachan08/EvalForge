class ReliabilityAnalysis:
    REQUIRED_METRICS=[
        "consistency",
        "position_bias",
        "verbosity_bias"
    ]
    def generate_report(self,statistical_results:dict,experiment_report:dict)->dict:
        if not statistical_results:
            raise ValueError("Statistical results cannot be empty.")
        if "judge_name" not in experiment_report:
            raise ValueError("Experiment report must contain judge_name.")
        if "experiments" not in experiment_report:
            raise ValueError("Experiment report must contain experiments.")
        if "reliability_metrics" not in experiment_report:
            raise ValueError("Experiment report must contain reliability_metrics.")
        reliability_metrics=experiment_report["reliability_metrics"]
        for metric in self.REQUIRED_METRICS:
            if metric not in reliability_metrics:
                raise ValueError(
                    f"Experiment report is missing {metric} metrics."
                )

        return {
            "judge_name": experiment_report["judge_name"],

            "human_agreement": statistical_results,

            "llm_consistency": reliability_metrics["consistency"],

            "position_bias": reliability_metrics["position_bias"],

            "verbosity_bias": reliability_metrics["verbosity_bias"],

            "experiment_details": experiment_report["experiments"],
        }
