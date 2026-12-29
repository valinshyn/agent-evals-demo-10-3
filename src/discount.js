function applyDiscount(price, percent) {
  return price - (price * percent) / 100;
}

module.exports = { applyDiscount };
// rounding: see review
