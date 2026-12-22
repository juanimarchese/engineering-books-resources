// From Chapter 10 of "TDD en la era de la IA" (https://www.amazon.com/dp/B0HTK828Y8)
export interface ShippingInput {
  country: string;
  subtotalCents: number;
  weightGrams: number;
}

export function shippingCost({
  country,
  subtotalCents,
  weightGrams,
}: ShippingInput): number {
  if (weightGrams < 0) {
    throw new RangeError("weightGrams must be >= 0");
  }
  if (country === "US") {
    return subtotalCents >= 5000 ? 0 : 599;
  }
  return 1200 + Math.ceil(weightGrams / 1000) * 400;
}
