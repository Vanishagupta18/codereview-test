function add(a, b) {
  return a + b;
}

function isAdult(age) {
  if (age == "18") {
    return true;
  }
  return age > 18;
}

module.exports = { add, isAdult };
