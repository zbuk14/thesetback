import cityData from '../data/city-proforma.json';
import { calculateDcProforma, type DcInputValues } from './dcProforma';

type Fields = Record<string, unknown>;

/** Keeps the { value } fields of a city-proforma.json block, as plain values. */
function values(block: Fields): Fields {
  return Object.fromEntries(
    Object.entries(block).flatMap(([key, field]) =>
      field && typeof field === 'object' && 'value' in field ? [[key, field.value]] : []
    )
  );
}

/**
 * Runs the calculator's model for one city, by the name used in its report.
 * Throws when a city has no model, so a figure can never be guessed.
 */
export function getCityReturns(cityName: string) {
  const city = Object.values(cityData.cities as Record<string, Fields>).find((c) => c.name === cityName);
  if (!city) throw new Error(`No model for "${cityName}" in src/data/city-proforma.json`);

  const { unit_mix, ...inputs } = { ...values(cityData.shared), ...values(city) };
  const sqftPerUnit = Object.values(unit_mix as Record<string, { share: number; nrsf: number }>).reduce(
    (sum, unit) => sum + unit.share * unit.nrsf,
    0
  );
  const result = calculateDcProforma(inputs as unknown as DcInputValues, sqftPerUnit);

  return {
    earns: result.returnOnCost,
    needs: result.requiredReturn,
    /** Finished value as a share of what the building cost. */
    valueToCost: result.impliedStabilizedValue / result.totalDevelopmentCost,
  };
}
