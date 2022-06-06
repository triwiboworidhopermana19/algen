import { reactive, readonly, toRefs, watch } from "@vue/composition-api";

const usePost = (path, config) => {
  const state = reactive({
    loading: false,
    error: null,
    errorMessage: "",
    result: null,
  });

  const execute = async (data) => {
    state.loading = true;

    try {
      const response = await window.axios.post(path, data, config);

      state.result = response.data;
    } catch (error) {
      state.error = error;
      state.errorMessage =
        error?.response?.status === 422
          ? "Data yang diberikan tidak valid!"
          : "Terjadi kesalahan. Tidak dapat melanjutkan permintaan!";
    } finally {
      state.loading = false;
    }
  };

  return {
    execute,
    ...readonly(toRefs(state)),
  };
};

export { usePost };
