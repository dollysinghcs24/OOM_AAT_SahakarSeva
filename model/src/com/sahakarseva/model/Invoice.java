package com.sahakarseva.model;

public class Invoice {
    private final double labourCharge, materialCharge, welfareShare, societyFee;
    Invoice(double labour, double material) {
        labourCharge = labour; materialCharge = material;
        welfareShare = Math.round(labour * 0.02); societyFee = Math.round(labour * 0.05);
    }
    /** derived attribute /total */
    public double getTotal() { return labourCharge + materialCharge + welfareShare + societyFee; }
    public double getWelfareShare() { return welfareShare; }
}
