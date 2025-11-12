`timescale 1ns/1ns
module onehot_mux (
  input        clk,
  input        rst_n,
  input  [3:0] onehot_sel,
  input  [1:0] bcd_sel,
  input  [7:0] in0,
  input  [7:0] in1,
  input  [7:0] in2,
  input  [7:0] in3,
  output reg [7:0] mux_out,
  output reg [3:0] demux_out,
  output reg [1:0] bcd_out,
  output reg [3:0] onehot_out
);

  wire [7:0] mux_result = (onehot_sel[0]) ? in0 :
                          (onehot_sel[1]) ? in1 :
                          (onehot_sel[2]) ? in2 :
                          (onehot_sel[3]) ? in3 : 8'h00;

  wire [1:0] oh_to_bcd = (onehot_sel == 4'b0001) ? 2'b00 :
                         (onehot_sel == 4'b0010) ? 2'b01 :
                         (onehot_sel == 4'b0100) ? 2'b10 :
                         (onehot_sel == 4'b1000) ? 2'b11 : 2'b00;

  wire [3:0] bcd_to_oh = (bcd_sel == 2'b00) ? 4'b0001 :
                         (bcd_sel == 2'b01) ? 4'b0010 :
                         (bcd_sel == 2'b10) ? 4'b0100 :
                         (bcd_sel == 2'b11) ? 4'b1000 : 4'b0000;

  reg [7:0] mux_pipe;
  reg [3:0] oh_pipe1, oh_pipe2, oh_pipe3;
  reg [1:0] bcd_pipe1, bcd_pipe2;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      mux_out <= 8'h00;
      mux_pipe <= 8'h00;
      oh_pipe1 <= 4'h0;
      oh_pipe2 <= 4'h0;
      oh_pipe3 <= 4'h0;
      demux_out <= 4'h0;
      onehot_out <= 4'b0000;
      bcd_pipe1 <= 2'b00;
      bcd_pipe2 <= 2'b00;
      bcd_out <= 2'b00;
    end else begin
      mux_pipe <= mux_result;
      mux_out <= mux_pipe;

      oh_pipe1 <= bcd_to_oh;
      oh_pipe2 <= oh_pipe1;
      oh_pipe3 <= oh_pipe2;
      onehot_out <= oh_pipe2;
      demux_out <= oh_pipe3;

      bcd_pipe1 <= oh_to_bcd;
      bcd_pipe2 <= bcd_pipe1;
      bcd_out <= bcd_pipe2;
    end
  end

endmodule
