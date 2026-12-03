package com.sahakarseva.model;

/** Publisher-Subscriber pattern: every notification channel implements this. */
public interface Subscriber { void onEvent(BookingEvent e); }
