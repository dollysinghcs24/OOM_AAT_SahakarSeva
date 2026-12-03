package com.sahakarseva.model;

public class Review {
    private final int stars; private final String comment;
    public Review(int stars, String comment) {
        if (stars < 1 || stars > 5) throw new IllegalArgumentException("stars must be in {1..5}");
        this.stars = stars; this.comment = comment;
    }
    public int getStars() { return stars; }
}
