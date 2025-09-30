package org.tensorics.core.tensorbacked;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.Test;
import org.tensorics.core.tensor.Tensor;
import org.tensorics.core.tensorbacked.annotation.Dimensions;
import org.tensorics.core.tensorbacked.dimtyped.Tensorbacked1d;

public class ValueTypeDeterminationTest {

  @Test
  public void valueTypeWorksForInherited() {
    Class<?> valueType = TensorbackedInternals.valueTypeFrom(AnInheritedTensorbacked.class);
    assertThat(valueType).isEqualTo(Double.class);
  }

  @Test
  public void valueTypeWorksForInterface() {
    Class<?> valueType = TensorbackedInternals.valueTypeFrom(AnInterfaceDerivedTensorbacked.class);
    assertThat(valueType).isEqualTo(Double.class);
  }

  @Dimensions({String.class, Integer.class})
  public static class AnInheritedTensorbacked extends AbstractTensorbacked<Double> {

    public AnInheritedTensorbacked(Tensor<Double> tensor) {
      super(tensor);
    }
  }

  public interface AnInterfaceDerivedTensorbacked extends Tensorbacked1d<String, Double> {}
}
