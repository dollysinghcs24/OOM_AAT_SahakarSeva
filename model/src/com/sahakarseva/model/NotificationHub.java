package com.sahakarseva.model;

import java.util.ArrayList;
import java.util.List;

/** Publisher in the Publisher-Subscriber pattern (Fig 6.1a). */
public class NotificationHub {
    private static final NotificationHub INSTANCE = new NotificationHub();
    private final List<Subscriber> subscribers = new ArrayList<>();
    public static NotificationHub get() { return INSTANCE; }
    public void subscribe(Subscriber s) { subscribers.add(s); }
    public void publish(BookingEvent e) { subscribers.forEach(s -> s.onEvent(e)); }
}
