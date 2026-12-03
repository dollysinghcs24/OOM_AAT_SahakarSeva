package com.sahakarseva.model;

public class ServiceType {
    private final Category category;
    private final double baseRatePerHour;
    public ServiceType(Category c, double rate) { category = c; baseRatePerHour = rate; }
    public double estimateFare(double hours) { return baseRatePerHour * hours; }
    public Category getCategory() { return category; }
}
