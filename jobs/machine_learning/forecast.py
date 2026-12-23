"""Direct multi-horizon forecasts with chronological selection and backtesting."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

<<<<<<< Updated upstream
class InsufficientDataError(ValueError):
    pass
=======
NAIVE = 'naive_last_observation'
MOVING = 'moving_average_3'
RF = 'random_forest'
MIN_TRAIN_ORIGINS = 3
MIN_TRAIN_ROWS = 12
MIN_VALIDATION_ORIGINS = 2
TEST_ORIGINS = 2


def _train_at(data, origin):
    # At the end of origin month, only targets already observed are available.
    return data[data.target_month <= origin]


def _can_fit(train):
    # A panel with many groups in only one month is not a long time series.
    return len(train) >= MIN_TRAIN_ROWS and train.month.nunique() >= MIN_TRAIN_ORIGINS


def _fit(train, features):
    used = [f for f in features if train[f].notna().any()]
    x = ['group_code'] + used
    prep = ColumnTransformer([
        ('group', OneHotEncoder(handle_unknown='ignore'), ['group_code']),
        ('num', SimpleImputer(strategy='median', add_indicator=True), used),
    ])
    model = Pipeline([
        ('prep', prep),
        ('rf', RandomForestRegressor(n_estimators=200, min_samples_leaf=2,
                                     random_state=42, n_jobs=1)),
    ])
    return model.fit(train[x], train.target), x


def _evaluate(data, origins, features, use_rf):
    actual = []
    predicted = {NAIVE: [], MOVING: []}
    if use_rf:
        predicted[RF] = []
    for origin in origins:
        fold = data[data.month == origin]
        actual.extend(fold.target)
        predicted[NAIVE].extend(fold.posting_count)
        predicted[MOVING].extend(fold.rolling3)
        if use_rf:
            train = _train_at(data, origin)
            model, x = _fit(train, features)
            predicted[RF].extend(np.maximum(0, model.predict(fold[x])))
    return {
        name: (float(mean_absolute_error(actual, values)),
               float(np.sqrt(mean_squared_error(actual, values))))
        for name, values in predicted.items()
    } if actual else {}

>>>>>>> Stashed changes

def run(prepared, config):
    panel = prepared['panel'].sort_values(['group_code', 'month']).copy()
    months = prepared['months']
    horizon = int(config.get('forecast_horizon', 3))
    if not 1 <= horizon <= 6:
        raise ValueError('forecast_horizon must be between 1 and 6')
    short = len(months) < max(18, 12 + 2 * horizon)
    if len(months) < max(8, 5 + horizon):
        raise InsufficientDataError(
            f'Forecast requires at least {max(8, 5 + horizon)} reviewed months')
    grouped = panel.groupby('group_code').posting_count
    panel['lag1'] = grouped.shift(1)
    panel['lag2'] = grouped.shift(2)
    panel['rolling3'] = grouped.transform(lambda s: s.rolling(3).mean())
    panel['month_sin'] = np.sin(2 * np.pi * panel.month.dt.month / 12)
    panel['month_cos'] = np.cos(2 * np.pi * panel.month.dt.month / 12)
    # Conservative two-year delay is a proxy, not proof of publication dates.
    lag = panel.assign(feature_year=panel.year - 2)
    edu = prepared['annual_education'][['group_code', 'year', 'quota',
                                        'quota_coverage', 'school_count']].rename(
        columns={'year': 'feature_year'})
    lag = lag.merge(edu, on=['group_code', 'feature_year'], how='left', validate='m:1')
    covered = lag.quota_coverage >= float(config.get('min_quota_coverage', .7))
    lag['quota'] = lag.quota.where(covered)
    eco = prepared['economy'].rename(columns={'year': 'feature_year'})
    if len(eco):
        lag = lag.merge(eco, on=['group_code', 'feature_year'], how='left', validate='m:1')
    features = ['posting_count', 'lag1', 'lag2', 'rolling3', 'month_sin',
                'month_cos', 'quota', 'school_count'] + [c for c in lag if c.startswith('eco_')]
    scores, predictions, estimators = [], [], {}
    for h in range(1, horizon + 1):
        d = lag.copy()
        d['target'] = d.groupby('group_code').posting_count.shift(-h)
        d['target_month'] = d.month + h
        valid = d.dropna(subset=['lag2', 'target']).copy()
        origins = sorted(valid.month.unique())
        if len(origins) < TEST_ORIGINS:
            raise InsufficientDataError(f'No two historical test origins at horizon {h}')
        test_origins = origins[-TEST_ORIGINS:]
        # Selection outcomes must be known by the first test origin, and
        # selection and test origins never overlap. This also separates targets.
        eligible = [o for o in origins[:-TEST_ORIGINS] if o + h <= test_origins[0]]
        rf_origins = [o for o in eligible if _can_fit(_train_at(valid, o))]
        use_rf = len(rf_origins) >= MIN_VALIDATION_ORIGINS
        validation_origins = rf_origins if use_rf else eligible
        validation = _evaluate(valid, validation_origins, features, use_rf)
        # No validation data -> pre-declared naive benchmark; never choose on test.
        selected = min(validation, key=lambda name: validation[name][0]) if validation else NAIVE
        test = _evaluate(valid, test_origins, features, use_rf)
        first_train = _train_at(valid, test_origins[0])
        first_test = valid[valid.month.isin(test_origins)]
        used = [f for f in features if first_train[f].notna().any()] if use_rf else []
        last = d[d.month == months[-1]].copy()
        if selected == RF:
            model, x = _fit(valid, features)
            estimators[h] = model
            last_pred = np.maximum(0, model.predict(last[x]))
        elif selected == MOVING:
            last_pred = last.rolling3.to_numpy()
        else:
            last_pred = last.posting_count.to_numpy()
        vmae = validation.get(selected, (np.nan, np.nan))[0]
        tmae, trmse = test[selected]
        scores.append(dict(
            horizon=h, train_rows=len(first_train) if use_rf else 0,
            train_origin_months=first_train.month.nunique() if use_rf else 0,
            test_rows=len(first_test), test_start=str(test_origins[0]),
            test_origins=len(test_origins),
            validation_start=str(validation_origins[0]) if validation_origins else None,
            validation_end=str(validation_origins[-1]) if validation_origins else None,
            validation_origins=len(validation_origins),
            validation_rows=int(valid.month.isin(validation_origins).sum()),
            rf_mae=test.get(RF, (np.nan, np.nan))[0],
            rf_rmse=test.get(RF, (np.nan, np.nan))[1],
            naive_mae=test[NAIVE][0], moving_average_mae=test[MOVING][0],
            validation_rf_mae=validation.get(RF, (np.nan, np.nan))[0],
            validation_naive_mae=validation.get(NAIVE, (np.nan, np.nan))[0],
            validation_moving_average_mae=validation.get(MOVING, (np.nan, np.nan))[0],
            selected_model=selected, selected_validation_mae=vmae,
            selected_test_mae=tmae, selected_test_rmse=trmse,
            features=','.join(used),
        ))
        for row, y in zip(last.itertuples(), last_pred):
            previous = float(row.posting_count)
            predictions.append(dict(group_code=row.group_code, origin_month=str(row.month),
                forecast_month=str(row.month + h), horizon=h, forecast_postings=float(y),
                last_month_postings=previous, growth_pct=(100 * (y / previous - 1) if previous > 0 else None),
                selected_model=selected, validation_mae=vmae,
                selected_test_mae=tmae, selected_test_rmse=trmse,
                lagged_quota=row.quota, lagged_quota_year=row.feature_year))
    result = pd.DataFrame(predictions)
    names = prepared['annual_education'].sort_values('year').drop_duplicates(
        'group_code', keep='last')[['group_code', 'group_name']]
    result = result.merge(names, on='group_code', how='left', validate='m:1')

    def correlation(x):
        paired = pd.DataFrame({'x': x, 'y': result.loc[x.index, 'lagged_quota']}).dropna()
        if len(paired) < 3 or paired.x.nunique() < 2 or paired.y.nunique() < 2:
            return np.nan
        return paired.x.corr(paired.y, method='spearman')

    result['spearman_forecast_lagged_quota'] = result.groupby('horizon')['forecast_postings'].transform(correlation)
    metrics = pd.DataFrame(scores)
    for frame in (result, metrics):
        frame['analysis_mode'] = ('exploratory_short_history' if short else
                                  'standard_history' if config.get('crawl_coverage_verified') else
                                  'exploratory_unverified_coverage')
        frame['limitation'] = ('Observed mapped postings only; not total labor demand. '
                               'Model selected on earlier origins; final two origins held out for testing. '
                               'Annual features use a two-year publication-lag proxy.')
    return result, metrics, estimators
