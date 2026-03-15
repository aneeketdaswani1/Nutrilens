"use client";

interface NutritionCardProps {
  label: string;
  value: number;
  unit: string;
  target?: number;
  color: string;
}

export function NutritionCard({
  label,
  value,
  unit,
  target,
  color,
}: NutritionCardProps) {
  const percentage = target ? Math.round((value / target) * 100) : 0;

  return (
    <div className="bg-white rounded-lg shadow p-4">
      <h3 className="text-sm font-medium text-gray-600">{label}</h3>
      <div className="mt-2 flex items-baseline justify-between">
        <span className={`text-3xl font-bold text-${color}`}>
          {value.toFixed(1)}
        </span>
        <span className="text-xs text-gray-500">{unit}</span>
      </div>
      {target && (
        <div className="mt-3 w-full bg-gray-200 rounded-full h-2">
          <div
            className={`h-2 rounded-full bg-${color}`}
            style={{ width: `${Math.min(percentage, 100)}%` }}
          />
        </div>
      )}
      {target && (
        <p className="mt-1 text-xs text-gray-500">
          {percentage}% of {target} {unit}
        </p>
      )}
    </div>
  );
}

export default NutritionCard;
