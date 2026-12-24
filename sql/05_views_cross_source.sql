CREATE OR REPLACE VIEW delta.analytics.vw_cross_source_readiness
SECURITY INVOKER AS
WITH source_status AS (
    SELECT _publication_id,
           count(*) AS source_rows,
           count(DISTINCT source) AS distinct_sources,
           count(DISTINCT CASE WHEN source IN ('education','jobs','economy')
               AND dq_status = 'PASSED' THEN source END) AS passed_main_sources,
           count_if(source_state = 'CARRIED_FORWARD') AS carried_sources,
           count_if(period_aligned IS FALSE) AS differently_labeled_periods,
           count_if(source_state = 'CARRIED_FORWARD'
                    AND (carry_reason IS NULL OR trim(carry_reason) = '')) AS missing_carry_reasons,
           max(_publication_batch_id) AS _publication_batch_id,
           max(_publication_period) AS _publication_period,
           max(_publication_source_states) AS _publication_source_states
    FROM delta.analytics.mart_publication_sources
    GROUP BY _publication_id
)
SELECT source_status.*,
       CASE WHEN passed_main_sources = 3 AND source_rows = distinct_sources
                      AND missing_carry_reasons = 0
            THEN 'SOURCES_READY_P5_NOT_CERTIFIED'
            ELSE 'BLOCKED_SOURCE_STATUS' END AS readiness_status,
       'NOT_EVALUATED' AS p5_mapping_and_grain_status,
       FALSE AS comparison_enabled,
       'Cần nghiệm thu mapping, kỳ, địa giới, grain và coverage trước khi so sánh.' AS limitation
FROM source_status;
