`timescale 1ns/1ns
module cordic_engine #(parameter ITERATIONS = 16) (
    input  wire                clk,
    input  wire                rst_n,
    input  wire                start,
    input  wire  signed [31:0] angle,
    output reg   signed [31:0] cos_out,
    output reg   signed [31:0] sin_out,
    output reg                 valid
);

    localparam signed [31:0] K_FACTOR = 32'sd39797;

    function [31:0] atan_lut;
        input [5:0] idx;
        begin
            case (idx)
                6'd0:  atan_lut = 32'sd843314857;
                6'd1:  atan_lut = 32'sd497837829;
                6'd2:  atan_lut = 32'sd263043836;
                6'd3:  atan_lut = 32'sd133525159;
                6'd4:  atan_lut = 32'sd67021687;
                6'd5:  atan_lut = 32'sd33543516;
                6'd6:  atan_lut = 32'sd16775851;
                6'd7:  atan_lut = 32'sd8388437;
                6'd8:  atan_lut = 32'sd4194280;
                6'd9:  atan_lut = 32'sd2097149;
                6'd10: atan_lut = 32'sd1048575;
                6'd11: atan_lut = 32'sd524288;
                6'd12: atan_lut = 32'sd262144;
                6'd13: atan_lut = 32'sd131072;
                6'd14: atan_lut = 32'sd65536;
                6'd15: atan_lut = 32'sd32768;
                default: atan_lut = 32'sd0;
            endcase
        end
    endfunction

    reg  signed [31:0] x, y, z;
    reg  [5:0]         iter;
    reg                processing;

    wire signed [31:0] x_shr = x >>> iter;
    wire signed [31:0] y_shr = y >>> iter;
    wire signed [31:0] atan_v = atan_lut(iter);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            x <= 0;
            y <= 0;
            z <= 0;
            iter <= 0;
            processing <= 0;
            cos_out <= 0;
            sin_out <= 0;
            valid <= 0;
        end else begin
            valid <= 1'b0;

            if (start && !processing) begin
                x <= K_FACTOR <<< 16;
                y <= 32'sd0;
                z <= angle;
                iter <= 6'd0;
                processing <= 1'b1;
            end else if (processing) begin
                if (iter < ITERATIONS[5:0]) begin
                    if (z[31] == 1'b0) begin
                        x <= x - y_shr;
                        y <= y + x_shr;
                        z <= z - atan_v;
                    end else begin
                        x <= x + y_shr;
                        y <= y - x_shr;
                        z <= z + atan_v;
                    end
                    iter <= iter + 6'd1;
                end else begin
                    cos_out <= x;
                    sin_out <= y;
                    valid <= 1'b1;
                    processing <= 1'b0;
                end
            end
        end
    end

endmodule
