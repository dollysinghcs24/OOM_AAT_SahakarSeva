package com.sahakarseva.model;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Dispatcher in the Client-Dispatcher-Server pattern (Fig 6.1b). */
public class MatchingDispatcher {
    private final Map<String, LabourCooperative> registry = new HashMap<>();
    private final double searchRadiusKm = 5;

    public void register(LabourCooperative society) {
        society.getServicePincodes().forEach(pin -> registry.put(pin, society));
    }
    public LabourCooperative locateServer(String pincode) { return registry.get(pincode); }

    public List<Worker> findWorkers(ServiceType t, String pincode, double lat, double lon) {
        LabourCooperative s = locateServer(pincode);
        if (s == null) return List.of();
        return s.findWorkers(t).stream()
                .filter(w -> w.distanceKm(lat, lon) <= searchRadiusKm)
                .sorted((a, b) -> Double.compare(a.distanceKm(lat, lon), b.distanceKm(lat, lon)))
                .limit(3).toList();
    }
}
