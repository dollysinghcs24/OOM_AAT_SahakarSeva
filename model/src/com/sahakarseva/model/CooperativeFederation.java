package com.sahakarseva.model;

import java.util.ArrayList;
import java.util.List;

public class CooperativeFederation {
    private final String federationId, state;
    private final List<LabourCooperative> societies = new ArrayList<>();  // aggregation 1..*
    public CooperativeFederation(String id, String state) { this.federationId = id; this.state = state; }
    public void affiliate(LabourCooperative s) { societies.add(s); }
    public String monthlyReport() { return federationId + " (" + state + "): " + societies.size() + " societies"; }
}
